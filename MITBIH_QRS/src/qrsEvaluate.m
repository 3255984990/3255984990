function [metrics, matchInfo] = qrsEvaluate(rLocs, refLocs, Fs, toleranceSec)
%QRSEVALUATE One-to-one QRS matching and detection metrics.
%
%   [metrics, matchInfo] = qrsEvaluate(rLocs, refLocs, Fs, toleranceSec)
%
%   Both rLocs and refLocs are 1-based sample positions in the same time
%   base.  The reference positions can be obtained from the MIT-BIH .atr
%   annotations with    refLocs = ann.samples(ann.isQrs) + 1.
%
%   Matching rule (as required by the assignment):
%     * tolerance +/- toleranceSec (default 0.15 s)
%     * one detection can match at most one reference and vice versa
%     * among all pairs inside the tolerance, the pair with the smallest
%       absolute time error is assigned first (global greedy min-error)
%
%   Metrics returned as FRACTIONS (multiply by 100 for percentages):
%       Se  = TP / (TP + FN)
%       PPV = TP / (TP + FP)
%       DER = (FP + FN) / Nref
%
%   matchInfo contains the matched indices (1-based into rLocs / refLocs),
%   the absolute errors in samples and seconds, and two logical masks that
%   mark matched detections and references.

if nargin < 4 || isempty(toleranceSec)
    toleranceSec = 0.15;
end
rLocs = sort(double(rLocs(:)));
refLocs = sort(double(refLocs(:)));
tolSamples = toleranceSec * Fs;

% ---- collect all candidate pairs inside the tolerance window ----
% pairs = [abs error (samples), reference index, detection index]
pairs = zeros(0, 3);
j0 = 1;
nDet = numel(rLocs);
for i = 1:numel(refLocs)
    r = refLocs(i);
    while j0 <= nDet && rLocs(j0) < r - tolSamples
        j0 = j0 + 1;
    end
    j = j0;
    while j <= nDet && rLocs(j) <= r + tolSamples
        pairs(end+1, :) = [abs(rLocs(j) - r), i, j]; %#ok<AGROW>
        j = j + 1;
    end
end

% ---- global greedy assignment, smallest error first ----
usedRef = false(numel(refLocs), 1);
usedDet = false(numel(rLocs), 1);
matchRef = zeros(0, 1);
matchDet = zeros(0, 1);
matchErr = zeros(0, 1);

if ~isempty(pairs)
    pairs = sortrows(pairs, [1 2 3]);
    for t = 1:size(pairs, 1)
        i = pairs(t, 2);
        j = pairs(t, 3);
        if ~usedRef(i) && ~usedDet(j)
            usedRef(i) = true;
            usedDet(j) = true;
            matchRef(end+1, 1) = i; %#ok<AGROW>
            matchDet(end+1, 1) = j; %#ok<AGROW>
            matchErr(end+1, 1) = pairs(t, 1); %#ok<AGROW>
        end
    end
end

TP = numel(matchRef);
FP = numel(rLocs) - TP;
FN = numel(refLocs) - TP;
Nref = numel(refLocs);
Ndet = numel(rLocs);

if TP + FN > 0
    Se = TP / (TP + FN);
else
    Se = NaN;
end
if TP + FP > 0
    PPV = TP / (TP + FP);
else
    PPV = NaN;
end
if Nref > 0
    DER = (FP + FN) / Nref;
else
    DER = NaN;
end

metrics = struct();
metrics.Nref = Nref;
metrics.Ndet = Ndet;
metrics.TP = TP;
metrics.FP = FP;
metrics.FN = FN;
metrics.Se = Se;          % fraction
metrics.PPV = PPV;        % fraction
metrics.DER = DER;        % fraction
metrics.toleranceSec = toleranceSec;

matchInfo = struct();
matchInfo.refIdx = matchRef;
matchInfo.detIdx = matchDet;
matchInfo.errSamples = matchErr;
matchInfo.errSec = matchErr / Fs;
matchInfo.matchedRefMask = usedRef;
matchInfo.matchedDetMask = usedDet;

end
