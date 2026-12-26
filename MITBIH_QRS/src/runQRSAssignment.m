function runQRSAssignment()
%RUNQRSASSIGNMENT Run the entire MIT-BIH QRS detection assignment.
%
%   runQRSAssignment
%
%   Reads the 8 development and 6 test records, runs qrsDetect, evaluates
%   the one-to-one matching metrics, saves CSV/MAT results and the figures
%   used in the report.  All time parameters used by the detector are in
%   seconds; the evaluation tolerance is 0.15 s.
%
%   Required: MATLAB + Signal Processing Toolbox (butter/filtfilt).

rootDir = fileparts(fileparts(mfilename('fullpath')));
srcDir = fullfile(rootDir, 'src');
dataDir = fullfile(rootDir, 'data', 'mitdb');
resDir = fullfile(rootDir, 'results');
addpath(srcDir);
if ~exist(resDir, 'dir')
    mkdir(resDir);
end

devRecs  = {'101','106','108','109','112','114','115','116'};
testRecs = {'100','103','105','111','113','117'};
allRecs = [devRecs, testRecs];
isTest = [false(1, numel(devRecs)), true(1, numel(testRecs))];
tolSec = 0.15;
params = qrsDefaultParams();

nAll = numel(allRecs);
recCell = cell(nAll, 1);
groupCell = cell(nAll, 1);
channelCell = cell(nAll, 1);
Nref = zeros(nAll, 1);
Ndet = zeros(nAll, 1);
TP = zeros(nAll, 1);
FP = zeros(nAll, 1);
FN = zeros(nAll, 1);
Se = nan(nAll, 1);
PPV = nan(nAll, 1);
DER = nan(nAll, 1);
detectTimeSec = zeros(nAll, 1);

fprintf('MIT-BIH QRS detection (fixed parameters, tolerance = %.2f s)\n', tolSec);
fprintf('%4s %10s %6s %6s %5s %4s %4s %8s %8s %8s %8s\n', ...
    'rec', 'group', 'Nref', 'Ndet', 'TP', 'FP', 'FN', 'Se(%)', 'PPV(%)', 'DER(%)', 'time(s)');

for i = 1:nAll
    rec = allRecs{i};
    [ecg, Fs, info] = mitdbReadRecord(fullfile(dataDir, rec));
    ann = mitdbReadAnnotations(fullfile(dataDir, [rec '.atr']));
    refLocs = ann.samples(ann.isQrs) + 1;      % WFDB 0-based -> MATLAB 1-based

    t0 = tic;
    [rLocs, ~] = qrsDetect(ecg, Fs, params);
    detectTimeSec(i) = toc(t0);

    [m, ~] = qrsEvaluate(rLocs, refLocs, Fs, tolSec);

    recCell{i} = rec;
    if isTest(i), groupCell{i} = 'test'; else, groupCell{i} = 'development'; end
    channelCell{i} = info.selectedChannelLabel;
    Nref(i) = m.Nref;
    Ndet(i) = m.Ndet;
    TP(i) = m.TP;
    FP(i) = m.FP;
    FN(i) = m.FN;
    Se(i) = 100 * m.Se;
    PPV(i) = 100 * m.PPV;
    DER(i) = 100 * m.DER;

    fprintf('%4s %10s %6d %6d %5d %4d %4d %8.2f %8.2f %8.2f %8.2f\n', ...
        rec, groupCell{i}, Nref(i), Ndet(i), TP(i), FP(i), FN(i), ...
        Se(i), PPV(i), DER(i), detectTimeSec(i));
end

T = table(recCell, groupCell, channelCell, Nref, Ndet, TP, FP, FN, ...
    Se, PPV, DER, detectTimeSec, ...
    'VariableNames', {'Record','Group','Channel','Nref','Ndet','TP','FP','FN', ...
    'Se_percent','PPV_percent','DER_percent','TimeSec'});

devTable = T(strcmp(T.Group, 'development'), :);
testTable = T(strcmp(T.Group, 'test'), :);
allTable = T;

devAggregate = aggregateMetrics(devTable);
testAggregate = aggregateMetrics(testTable);
allAggregate = aggregateMetrics(allTable);

fprintf('\nMicro-averaged results\n');
fprintf('development: Nref=%d  TP=%d  FP=%d  FN=%d  Se=%.2f%%  PPV=%.2f%%  DER=%.2f%%\n', ...
    devAggregate.Nref, devAggregate.TP, devAggregate.FP, devAggregate.FN, ...
    devAggregate.Se, devAggregate.PPV, devAggregate.DER);
fprintf('test       : Nref=%d  TP=%d  FP=%d  FN=%d  Se=%.2f%%  PPV=%.2f%%  DER=%.2f%%\n', ...
    testAggregate.Nref, testAggregate.TP, testAggregate.FP, testAggregate.FN, ...
    testAggregate.Se, testAggregate.PPV, testAggregate.DER);

writetable(testTable, fullfile(resDir, 'test_metrics.csv'));
writetable(devTable,  fullfile(resDir, 'dev_metrics.csv'));
writetable(allTable,  fullfile(resDir, 'all_metrics.csv'));
save(fullfile(resDir, 'metrics_summary.mat'), ...
    'devTable','testTable','allTable', ...
    'devAggregate','testAggregate','allAggregate', ...
    'params','devRecs','testRecs','tolSec');

% ---- figures used in the report ----
plotRecordWindow('100', 2.0, 10.0, dataDir, params, ...
    fullfile(resDir, 'fig_record100.png'));
plotRecordWindow('105', 1028.4, 1031.4, dataDir, params, ...
    fullfile(resDir, 'fig_record105.png'));
plotPipelineFigure('100', 2.0, 7.0, dataDir, params, ...
    fullfile(resDir, 'fig_pipeline.png'));
plotTestMetrics(testTable, testAggregate, ...
    fullfile(resDir, 'fig_test_metrics.png'));

fprintf('\nFinished. Results written to:\n  %s\n', resDir);
end


% =========================================================================
function agg = aggregateMetrics(T)
agg = struct();
agg.Nref = sum(T.Nref);
agg.TP = sum(T.TP);
agg.FP = sum(T.FP);
agg.FN = sum(T.FN);
agg.Ndet = sum(T.Ndet);
agg.Se = 100 * agg.TP / (agg.TP + agg.FN);
agg.PPV = 100 * agg.TP / (agg.TP + agg.FP);
agg.DER = 100 * (agg.FP + agg.FN) / agg.Nref;
end


% =========================================================================
function h = addRefLines(refLocs, Fs, t0, t1, yl, color, style, width)
h = [];
for k = 1:numel(refLocs)
    t = (refLocs(k) - 1) / Fs;
    if t < t0 || t > t1
        continue;
    end
    hh = plot([t t], yl, style, 'Color', color, 'LineWidth', width);
    if isempty(h)
        h = hh;
    end
end
end


% =========================================================================
function plotRecordWindow(rec, t0, t1, dataDir, params, outFile)
[ecg, Fs, info] = mitdbReadRecord(fullfile(dataDir, rec));
ann = mitdbReadAnnotations(fullfile(dataDir, [rec '.atr']));
refLocs = ann.samples(ann.isQrs) + 1;
[rLocs, ~] = qrsDetect(ecg, Fs, params);
[~, mi] = qrsEvaluate(rLocs, refLocs, Fs, 0.15);

i0 = max(1, floor(t0 * Fs) + 1);
i1 = min(numel(ecg), ceil(t1 * Fs));
t = (i0-1:i1-1)' / Fs;
ecgWin = ecg(i0:i1);

detIn = (rLocs - 1) / Fs >= t0 & (rLocs - 1) / Fs <= t1;
refIn = (refLocs - 1) / Fs >= t0 & (refLocs - 1) / Fs <= t1;
tpLocs = rLocs(detIn & mi.matchedDetMask);
fpLocs = rLocs(detIn & ~mi.matchedDetMask);
missRef = refLocs(refIn & ~mi.matchedRefMask);

fig = figure('Visible', 'off', 'Color', 'w', 'Position', [100 100 1200 420]);
ax = axes(fig);
hold(ax, 'on');
plot(ax, t, ecgWin, 'Color', [0.1 0.3 0.75], 'LineWidth', 0.9);
yl = [min(ecgWin) max(ecgWin)];
if yl(2) == yl(1), yl = yl + [-1 1]; end
pad = 0.08 * (yl(2) - yl(1));
yl = yl + [-pad pad];
ylim(ax, yl);
xlim(ax, [t0 t1]);

hRef = addRefLines(refLocs, Fs, t0, t1, yl, [0 0.55 0.1], ':', 1.0);
hMiss = addRefLines(missRef, Fs, t0, t1, yl, [0.75 0 0.75], '--', 1.3);
hTP = [];
hFP = [];
if ~isempty(tpLocs)
    hTP = plot(ax, (tpLocs-1)/Fs, ecg(tpLocs), 'o', ...
        'Color', [0.85 0.1 0.1], 'MarkerFaceColor', [0.85 0.1 0.1], 'MarkerSize', 4.5);
end
if ~isempty(fpLocs)
    hFP = plot(ax, (fpLocs-1)/Fs, ecg(fpLocs), '^', ...
        'Color', [1 0.45 0], 'MarkerFaceColor', [1 0.65 0.1], 'MarkerSize', 5);
    for k = 1:numel(fpLocs)
        text(ax, (fpLocs(k)-1)/Fs, ecg(fpLocs(k)) + 0.035*(yl(2)-yl(1)), ...
            'FP', 'Color', [0.85 0.35 0], 'FontSize', 8, 'HorizontalAlignment', 'center');
    end
end
xlabel(ax, 'Time (s)');
ylabel(ax, 'ECG (mV)');
title(ax, sprintf('Record %s: expert annotations and detected R peaks', rec));
grid(ax, 'on');

handles = []; labels = {};
if ~isempty(hRef), handles(end+1)=hRef; labels{end+1}='Expert beat'; end
handles(end+1) = hTP; labels{end+1} = 'Detected (TP)';
if ~isempty(hFP), handles(end+1)=hFP; labels{end+1}='False positive (FP)'; end
if ~isempty(hMiss), handles(end+1)=hMiss; labels{end+1}='Missed reference (FN)'; end
% remove empty handle entries
good = arrayfun(@(h) ~isempty(h), handles);
legend(handles(good), labels(good), 'Location', 'best');
box(ax, 'on');
exportgraphics(fig, outFile, 'Resolution', 300);
close(fig);
fprintf('Figure saved: %s\n', outFile);
end


% =========================================================================
function plotPipelineFigure(rec, t0, t1, dataDir, params, outFile)
[ecg, Fs, ~] = mitdbReadRecord(fullfile(dataDir, rec));
[rLocs, dbg] = qrsDetect(ecg, Fs, params);

i0 = max(1, floor(t0 * Fs) + 1);
i1 = min(numel(ecg), ceil(t1 * Fs));
t = (i0-1:i1-1)' / Fs;

fig = figure('Visible', 'off', 'Color', 'w', 'Position', [100 100 1200 780]);
tl = tiledlayout(fig, 3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
nexttile(tl);
hold on;
plot(t, ecg(i0:i1), 'Color', [0.1 0.3 0.75], 'LineWidth', 0.9);
inWin = (rLocs - 1)/Fs >= t0 & (rLocs - 1)/Fs <= t1;
plot((rLocs(inWin)-1)/Fs, ecg(rLocs(inWin)), 'ro', 'MarkerFaceColor', 'r', 'MarkerSize', 4);
ylabel('ECG (mV)');
title(sprintf('Record %s: detection pipeline, %.0f-%.0f s', rec, t0, t1));
grid on;

nexttile(tl);
hold on;
plot(t, dbg.filtered(i0:i1), 'Color', [0.0 0.45 0.45], 'LineWidth', 0.9);
ylabel('Band-pass (mV)');
grid on;

nexttile(tl);
hold on;
plot(t, dbg.integrated(i0:i1), 'Color', [0.2 0.2 0.2], 'LineWidth', 0.9, 'DisplayName', 'Integration');
ci = dbg.candidateTimesSec >= t0 & dbg.candidateTimesSec <= t1;
plot(dbg.candidateTimesSec(ci), dbg.candidateValues(ci), '.', ...
    'Color', [0.35 0.35 0.35], 'MarkerSize', 5, 'DisplayName', 'Local maxima');
plot(dbg.candidateTimesSec(ci), dbg.threshold1(ci), 'r--', 'LineWidth', 1.1, 'DisplayName', 'THR1');
plot(dbg.candidateTimesSec(ci), dbg.threshold2(ci), 'Color', [1 0.55 0], ...
    'LineStyle', ':', 'LineWidth', 1.3, 'DisplayName', 'THR2');
acc = dbg.acceptedCandidateTimesSec;
acc = acc(acc >= t0 & acc <= t1);
if ~isempty(acc)
    [~, ia] = ismember(acc, dbg.candidateTimesSec);
    plot(acc, dbg.candidateValues(ia), 'bo', 'MarkerSize', 4, ...
        'MarkerFaceColor', [0.2 0.5 1], 'DisplayName', 'Accepted candidate');
end
xlabel('Time (s)');
ylabel('Integration');
legend('Location', 'best');
grid on;
box off;
exportgraphics(fig, outFile, 'Resolution', 300);
close(fig);
fprintf('Figure saved: %s\n', outFile);
end


% =========================================================================
function plotTestMetrics(T, agg, outFile)
x = (1:numel(T.Record))';
fig = figure('Visible', 'off', 'Color', 'w', 'Position', [100 100 1100 420]);
tl = tiledlayout(fig, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

nexttile(tl);
b = bar(x, [T.Se_percent, T.PPV_percent], 'grouped');
b(1).FaceColor = [0.25 0.45 0.8];
b(2).FaceColor = [0.9 0.55 0.2];
hold on;
yline(agg.Se, '--', 'Color', [0.25 0.45 0.8], 'LineWidth', 1);
yline(agg.PPV, ':', 'Color', [0.9 0.55 0.2], 'LineWidth', 1.2);
ylim([90 100.5]);
ylabel('Se / PPV (%)');
title('Sensitivity and positive predictive value');
xticks(x);
xticklabels(T.Record);
legend({'Se', 'PPV', 'Se aggregate', 'PPV aggregate'}, 'Location', 'southwest');
grid on;

nexttile(tl);
b2 = bar(x, T.DER_percent, 'FaceColor', [0.55 0.55 0.55]);
hold on;
yline(agg.DER, '--', 'Color', [0.8 0.2 0.2], 'LineWidth', 1.1);
ylim([0 max(2.2, max(T.DER_percent)+0.4)]);
ylabel('DER (%)');
xlabel('Test record');
title('Detection error rate');
xticks(x);
xticklabels(T.Record);
legend({'DER', 'DER aggregate'}, 'Location', 'northwest');
grid on;

exportgraphics(fig, outFile, 'Resolution', 300);
close(fig);
fprintf('Figure saved: %s\n', outFile);
end
