function [rLocs, debug] = qrsDetect(ecg, Fs, params)
%QRSDETECT Adaptive QRS / R-peak detector for a single-channel ECG.
%
%   [rLocs, debug] = qrsDetect(ecg, Fs, params)
%
%   Inputs
%     ecg    : continuous single-channel ECG (any consistent amplitude unit)
%     Fs     : sampling frequency in Hz
%     params : optional parameter struct (see qrsDefaultParams)
%
%   Outputs
%     rLocs  : N-by-1 vector of detected R-peak sample positions (1-based)
%     debug  : struct containing the intermediate signals, candidate peaks,
%              thresholds and decision codes.  All time vectors are in
%              seconds; candidateLocs / acceptedCandidateLocs are 1-based
%              sample indices.
%
%   Algorithm overview (Pan-Tompkins-like, implemented from scratch):
%     1) zero-phase 5-15 Hz Butterworth band-pass filter
%     2) five-point derivative
%     3) squaring and 150 ms moving-window integration
%     4) local-maximum candidate extraction
%     5) adaptive signal/noise thresholds SPKI/NPKI, refractory and T-wave
%        rejection, search-back over long RR gaps
%     6) weak-bump replacement / dominance suppression
%     7) R-peak refinement on the band-passed signal
%
%   No existing QRS detector (wfdb/gqrs/panTompkins/findpeaks-based QRS
%   toolboxes, etc.) is called.  Only general-purpose signal filtering and
%   the local peak search written in this file are used.
%
%   All time parameters are in seconds and are converted with Fs, therefore
%   the method does not assume a fixed sampling rate.

if nargin < 3 || isempty(params)
    params = qrsDefaultParams();
else
    params = fillMissingParams(params, qrsDefaultParams());
end
if nargin < 2 || ~isscalar(Fs) || ~isfinite(Fs) || Fs <= 0
    error('qrsDetect:BadFs', 'Fs must be a positive finite scalar.');
end
if isempty(ecg) || ~isvector(ecg)
    error('qrsDetect:BadSignal', 'ecg must be a non-empty vector.');
end

x = double(ecg(:));
N = numel(x);

% -------------------------------------------------------------------------
% 1) zero-phase band-pass filter (5-15 Hz by default)
% -------------------------------------------------------------------------
[b, a] = butter(params.filterOrder, ...
    [params.filterLowHz params.filterHighHz] / (Fs / 2), 'bandpass');
xf = filtfilt(b, a, x);
xf = xf(:);

% -------------------------------------------------------------------------
% 2) five-point derivative  (same normalisation as Pan-Tompkins)
% -------------------------------------------------------------------------
kernel = [1 2 0 -2 -1] / 8;
d = conv(xf, kernel, 'same');
d = d(:);

% -------------------------------------------------------------------------
% 3) squaring and moving-window integration
% -------------------------------------------------------------------------
sq = d .* d;
m = max(1, round(params.integrationWindowSec * Fs));
integ = conv(sq, ones(m, 1) / m, 'same');
integ = integ(:);

% -------------------------------------------------------------------------
% 4) local-maximum candidates
% -------------------------------------------------------------------------
if N < 3
    cand = zeros(0, 1);
else
    ip = find(integ(2:end-1) > integ(1:end-2) & ...
              integ(2:end-1) >= integ(3:end)) + 1;
    minSep = max(1, round(params.candidateMinSepSec * Fs));
    keep = zeros(numel(ip), 1);
    nKeep = 0;
    for ii = 1:numel(ip)
        idx = ip(ii);
        if nKeep > 0 && idx - keep(nKeep) < minSep
            if integ(idx) > integ(keep(nKeep))
                keep(nKeep) = idx;
            end
        else
            nKeep = nKeep + 1;
            keep(nKeep) = idx;
        end
    end
    cand = keep(1:nKeep);
end

nCand = numel(cand);

% trivial fallback for very short/flat signals
if nCand == 0
    rLocs = zeros(0, 1);
    if nargout > 1
        debug = makeDebug(xf, d, sq, integ, cand, [], [], [], [], [], ...
            zeros(0, 1), params, b, a, Fs, N);
    end
    return;
end

candVal = integ(cand);
candTimesSec = (cand - 1) / Fs;

% local slope magnitude (maximum |d| in a short window around the candidate)
wSlope = max(1, round(params.derivativeSlopeWindowSec * Fs));
slope = zeros(nCand, 1);
for k = 1:nCand
    a0 = max(1, cand(k) - wSlope);
    a1 = min(N, cand(k) + wSlope);
    slope(k) = max(abs(d(a0:a1)));
end

% -------------------------------------------------------------------------
% 5) adaptive thresholding
% -------------------------------------------------------------------------
inInit = candTimesSec <= params.initWindowSec;
if any(inInit)
    SPKI = max(candVal(inInit));
    NPKI = mean(candVal(inInit));
else
    nInit = max(1, min(N, round(params.initWindowSec * Fs)));
    SPKI = max(integ(1:nInit));
    NPKI = mean(integ(1:nInit));
end
if NPKI >= SPKI
    NPKI = 0.5 * SPKI;
end

refrN  = max(1, round(params.refractorySec * Fs));
twaveN = max(1, round(params.tWaveWindowSec * Fs));

th1Trace = zeros(nCand, 1);
decision = zeros(nCand, 1);
% decision code: 0 below THR1, 1 accepted, 2 refractory, 3 T-wave,
%                4 replaced by a stronger peak in the refractory window

accepted = zeros(nCand, 1);
nAcc = 0;
lastIdx = -Inf;
lastSlope = Inf;
lastVal = 0;
lastK = 0;

for k = 1:nCand
    idx = cand(k);
    val = candVal(k);
    th1 = NPKI + params.alpha1 * (SPKI - NPKI);
    th1Trace(k) = th1;

    if val > th1
        if idx - lastIdx < refrN
            % A stronger peak within the refractory window supersedes an
            % earlier small bump; this occurs frequently with baseline
            % noise / P-waves immediately before a QRS.
            if params.replaceRatio > 0 && nAcc > 0 && ...
                    val >= params.replaceRatio * lastVal
                accepted(nAcc) = k;           % replace last accepted peak
                decision(lastK) = 4;
                decision(k) = 1;
                lastIdx = idx;
                lastSlope = slope(k);
                lastVal = val;
                lastK = k;
                SPKI = (1 - params.signalLevelWeight) * SPKI + ...
                       params.signalLevelWeight * val;
            else
                decision(k) = 2;
            end
            continue;
        end

        isT = false;
        if params.tWaveRejection && idx - lastIdx < twaveN && ...
                slope(k) < params.tWaveSlopeRatio * lastSlope
            isT = true;
        end
        if isT
            decision(k) = 3;
            NPKI = (1 - params.noiseLevelWeight) * NPKI + ...
                   params.noiseLevelWeight * val;
            continue;
        end

        decision(k) = 1;
        nAcc = nAcc + 1;
        accepted(nAcc) = k;
        lastIdx = idx;
        lastSlope = slope(k);
        lastVal = val;
        lastK = k;
        SPKI = (1 - params.signalLevelWeight) * SPKI + ...
               params.signalLevelWeight * val;
    else
        NPKI = (1 - params.noiseLevelWeight) * NPKI + ...
               params.noiseLevelWeight * val;
    end
end

accepted = accepted(1:nAcc);

% -------------------------------------------------------------------------
% 6) search-back over long RR gaps (THR2 = searchbackAlpha * THR1)
% -------------------------------------------------------------------------
if params.searchback && ~isempty(accepted)
    acc = accepted;
    for it = 1:20
        if numel(acc) < 2
            break;
        end
        rrAll = diff(cand(acc));
        rrRef = median(rrAll);
        if isempty(rrRef) || ~isfinite(rrRef)
            break;
        end
        inserted = false;
        for j = 1:numel(acc)-1
            t0 = cand(acc(j));
            t1 = cand(acc(j+1));
            gap = t1 - t0;
            if gap <= params.searchbackFactor * rrRef || ...
                    gap > params.searchbackMaxGapSec * Fs
                continue;
            end
            lo = t0 + refrN;
            hi = t1 - refrN;
            if hi <= lo
                continue;
            end
            inGap = find(cand > lo & cand < hi);
            if isempty(inGap)
                continue;
            end
            good = inGap(candVal(inGap) > params.searchbackAlpha * th1Trace(inGap));
            if isempty(good)
                continue;
            end
            [~, imax] = max(candVal(good));
            kBest = good(imax);
            acc = sort([acc; kBest]); %#ok<AGROW>
            inserted = true;
            break;
        end
        if ~inserted
            break;
        end
    end
    accepted = acc;
end

accepted = unique(accepted);

% -------------------------------------------------------------------------
% 7) weak-bump dominance suppression
%    (a weak bump followed shortly by a much stronger peak is treated as a
%     P-wave / noise rather than as a separate QRS)
% -------------------------------------------------------------------------
domN = max(1, round(params.dominanceWindowSec * Fs));
if params.dominanceRatio > 1 && numel(accepted) > 1
    keep = zeros(0, 1);
    for i = 1:numel(accepted)
        keep(end+1, 1) = accepted(i); %#ok<AGROW>
        while numel(keep) >= 2
            k1 = keep(end-1);
            k2 = keep(end);
            if cand(k2) - cand(k1) <= domN && ...
                    candVal(k2) >= params.dominanceRatio * candVal(k1)
                keep(end-1) = [];
            else
                break;
            end
        end
    end
    accepted = keep;
end

% -------------------------------------------------------------------------
% 8) R-peak refinement on the band-passed signal
% -------------------------------------------------------------------------
rb = max(1, round(params.rSearchBeforeSec * Fs));
ra = max(1, round(params.rSearchAfterSec * Fs));
rLocs = zeros(numel(accepted), 1);
nR = 0;
for i = 1:numel(accepted)
    idx = cand(accepted(i));
    a0 = max(1, idx - rb);
    a1 = min(N, idx + ra);
    if a1 < a0
        continue;
    end
    [~, imax] = max(abs(xf(a0:a1)));
    nR = nR + 1;
    rLocs(nR) = a0 + imax - 1;
end
rLocs = rLocs(1:nR);
rLocs = unique(rLocs);

% merge detections that refine to almost the same position
mergeN = max(1, round(params.mergeWindowSec * Fs));
if numel(rLocs) > 1
    merged = zeros(numel(rLocs), 1);
    nM = 1;
    merged(1) = rLocs(1);
    for i = 2:numel(rLocs)
        r = rLocs(i);
        if r - merged(nM) < mergeN
            if abs(xf(r)) > abs(xf(merged(nM)))
                merged(nM) = r;
            end
        else
            nM = nM + 1;
            merged(nM) = r;
        end
    end
    rLocs = merged(1:nM);
end

% -------------------------------------------------------------------------
% debug information (only built when requested)
% -------------------------------------------------------------------------
if nargout > 1
    debug = makeDebug(xf, d, sq, integ, cand, candTimesSec, candVal, ...
        th1Trace, decision, slope, accepted, params, b, a, Fs, N);
    debug.threshold2 = params.searchbackAlpha * th1Trace;
    debug.rLocs = rLocs;
end

end % qrsDetect


% =========================================================================
function p = fillMissingParams(p, defaults)
fn = fieldnames(defaults);
for i = 1:numel(fn)
    if ~isfield(p, fn{i})
        p.(fn{i}) = defaults.(fn{i});
    end
end
end


% =========================================================================
function debug = makeDebug(xf, d, sq, integ, cand, candTimesSec, candVal, ...
    th1, decision, slope, accepted, params, b, a, Fs, N)
debug = struct();
debug.t = (0:N-1)' / Fs;                 % seconds
debug.Fs = Fs;
debug.nSamples = N;
debug.filtered = xf;                     % band-pass filtered ECG
debug.derivative = d;                    % 5-point derivative
debug.squared = sq;                      % squared derivative
debug.integrated = integ;                % moving-window integration
debug.candidateLocs = cand;              % 1-based sample indices
debug.candidateTimesSec = candTimesSec;  % seconds
debug.candidateValues = candVal;
debug.threshold1 = th1;
debug.decision = decision;
debug.slope = slope;
debug.acceptedCandidateLocs = cand(accepted);
debug.acceptedCandidateTimesSec = candTimesSec(accepted);
debug.filterB = b;
debug.filterA = a;
debug.params = params;
end
