function params = qrsDefaultParams()
%QRSDEFAULTPARAMS Default parameters for qrsDetect.
%
% All time parameters are expressed in SECONDS; all frequency parameters
% are expressed in Hz.  The detector converts every window length to
% samples using the sampling frequency Fs, so the algorithm is independent
% of any particular sampling rate (e.g. 360 Hz for MIT-BIH).
%
% The parameter values below were fixed after experiments on the MIT-BIH
% Records 100-117 used by this assignment.  The same parameter set is used
% for every record; no per-record tuning is performed.

params = struct();

% ---- preprocessing / QRS energy ----
params.filterLowHz        = 5.0;    % band-pass lower edge (Hz)
params.filterHighHz       = 15.0;   % band-pass upper edge (Hz)
params.filterOrder        = 2;      % Butterworth order (BandPass, zero phase)
params.integrationWindowSec = 0.15; % squaring + moving-average window (s)
params.candidateMinSepSec = 0.08;   % minimum spacing while collecting local maxima (s)
params.derivativeSlopeWindowSec = 0.06; % half-window for slope/T-wave feature (s)

% ---- adaptive thresholds ----
params.initWindowSec      = 2.0;    % initial learning window (s)
params.alpha1             = 0.20;   % THR1 = NPKI + alpha1*(SPKI-NPKI)
params.searchbackAlpha    = 0.40;   % THR2 = searchbackAlpha*THR1
params.signalLevelWeight  = 0.125;  % SPKI update weight
params.noiseLevelWeight   = 0.125;  % NPKI update weight
params.refractorySec      = 0.21;   % refractory period (s)
params.searchbackFactor   = 1.66;   % search-back when RR > factor*median(RR)
params.searchbackMaxGapSec = 3.5;   % do not search across longer pauses (s)

% ---- T-wave rejection / weak-bump suppression ----
params.tWaveRejection      = true;
params.tWaveWindowSec      = 0.36;  % candidate within this interval after a QRS (s)
params.tWaveSlopeRatio     = 0.60;  % reduce to T-wave if slope < ratio*previous slope
params.replaceRatio        = 0.80;  % stronger peak inside refractory supersedes earlier bump
params.dominanceWindowSec  = 0.25;  % weak bump shortly before a stronger peak (s)
params.dominanceRatio      = 1.20;  % later peak >= ratio*earlier peak -> drop earlier

% ---- final R-peak refinement ----
params.rSearchBeforeSec   = 0.12;   % search max |band-pass| before integration peak (s)
params.rSearchAfterSec    = 0.08;   % search max |band-pass| after  integration peak (s)
params.mergeWindowSec     = 0.10;   % merge refined detections closer than this (s)

% ---- enable/disable switches (useful for ablation) ----
params.searchback         = true;

end
