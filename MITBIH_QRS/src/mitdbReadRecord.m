function [sig, Fs, info] = mitdbReadRecord(recBase, channelSel)
%MITDBREADRECORD Read a WFDB/MIT-BIH record (.hea + format-212 .dat).
%
%   [sig, Fs, info] = mitdbReadRecord(recBase, channelSel)
%
%   recBase    : record path without extension, e.g. '...\data\mitdb\100'
%   channelSel : optional channel index or channel label (e.g. 'MLII').
%                Default: use 'MLII' when present, otherwise channel 1.
%
%   sig returns the selected channel in PHYSICAL units (mV in MIT-BIH),
%   as a column vector.  Fs is the sampling frequency in Hz.  info contains
%   the header fields and the selected channel information.
%
%   This reader is written from the WFDB file-format specification; it does
%   not require the WFDB toolbox.  Only MIT-BIH format 212 signals are
%   supported here.

recBase = char(recBase);
if endsWith(lower(recBase), '.hea')
    recBase = recBase(1:end-4);
end
heaPath = [recBase '.hea'];
if ~isfile(heaPath)
    error('mitdbReadRecord:NoHeader', 'Header not found: %s', heaPath);
end

% ---- read header ----
fid = fopen(heaPath, 'r');
if fid < 0
    error('mitdbReadRecord:OpenHeader', 'Cannot open %s', heaPath);
end
firstLine = strtrim(fgetl(fid));
parts = strsplit(firstLine);
if numel(parts) < 4
    fclose(fid);
    error('mitdbReadRecord:BadHeader', 'Malformed header first line.');
end
recName = parts{1};
nSig = str2double(parts{2});
Fs = str2double(parts{3});
nSamples = str2double(parts{4});

fileNames = cell(nSig, 1);
formats = zeros(nSig, 1);
gain = zeros(nSig, 1);
baseline = zeros(nSig, 1);
labels = cell(nSig, 1);
for i = 1:nSig
    line = strtrim(fgetl(fid));
    if ~ischar(line)
        fclose(fid);
        error('mitdbReadRecord:BadHeader', 'Unexpected end of header.');
    end
    p = strsplit(line);
    fileNames{i} = p{1};
    formats(i) = str2double(p{2});
    gainTok = p{3};
    tok = regexp(gainTok, '^\s*([-+0-9.eE]+)(?:\(([-+0-9.eE]+)\))?', ...
        'tokens', 'once');
    if isempty(tok)
        gain(i) = 1;
    else
        gain(i) = str2double(tok{1});
        if numel(tok) >= 2 && ~isempty(tok{2})
            baseline(i) = str2double(tok{2});
        elseif numel(p) >= 5
            baseline(i) = str2double(p{5});
        else
            baseline(i) = 0;
        end
    end
    if numel(p) >= 9
        labels{i} = strjoin(p(9:end), ' ');
    else
        labels{i} = sprintf('ch%d', i);
    end
end
commentLines = {};
while true
    line = fgetl(fid);
    if ~ischar(line)
        break;
    end
    line = strtrim(line);
    if isempty(line)
        continue;
    end
    if line(1) == '#'
        commentLines{end+1,1} = line(2:end); %#ok<AGROW>
    end
end
fclose(fid);

if any(formats ~= 212)
    error('mitdbReadRecord:UnsupportedFormat', ...
        'Only WFDB format 212 is supported (found %s).', mat2str(formats'));
end
if ~all(strcmp(fileNames, fileNames{1}))
    error('mitdbReadRecord:MultiFile', ...
        'Signals stored in different files are not supported.');
end
datPath = fullfile(fileparts(recBase), fileNames{1});
if ~isfile(datPath)
    error('mitdbReadRecord:NoData', 'Signal file not found: %s', datPath);
end

% ---- read format-212 packed 12-bit samples ----
fid = fopen(datPath, 'rb');
if fid < 0
    error('mitdbReadRecord:OpenData', 'Cannot open %s', datPath);
end
bytes = fread(fid, Inf, 'uint8=>uint8');
fclose(fid);

nTriples = floor(numel(bytes) / 3);
if nTriples == 0
    sig = zeros(0, 1);
    info = makeInfo(recName, nSig, Fs, nSamples, labels, gain, baseline, ...
        fileNames, formats, 0, '', commentLines);
    return;
end
B = reshape(bytes(1:3*nTriples), 3, nTriples);
s0 = double(B(1,:)) + 256 * double(bitand(B(2,:), 15));
s1 = double(B(3,:)) + 256 * double(bitshift(B(2,:), -4));
s0(s0 >= 2048) = s0(s0 >= 2048) - 4096;
s1(s1 >= 2048) = s1(s1 >= 2048) - 4096;

interleaved = [s0; s1];
interleaved = interleaved(:);
nValues = numel(interleaved);
if mod(nValues, nSig) ~= 0
    nValues = nValues - mod(nValues, nSig);
    interleaved = interleaved(1:nValues);
end
raw = reshape(interleaved, nSig, []);
nFrames = min(size(raw, 2), nSamples);
raw = raw(:, 1:nFrames);

% ---- convert ADC units to physical units ----
phys = (raw - baseline) ./ gain;

% ---- choose channel ----
if nargin < 2 || isempty(channelSel)
    ch = 1;
    for i = 1:nSig
        if strcmpi(labels{i}, 'MLII')
            ch = i;
            break;
        end
    end
elseif isnumeric(channelSel)
    ch = channelSel;
else
    ch = find(strcmpi(labels, char(channelSel)), 1);
    if isempty(ch)
        error('mitdbReadRecord:ChannelNotFound', ...
            'Channel label "%s" not found.', char(channelSel));
    end
end
if ch < 1 || ch > nSig
    error('mitdbReadRecord:ChannelIndex', 'Channel index out of range.');
end

sig = phys(ch, :)';
info = makeInfo(recName, nSig, Fs, nFrames, labels, gain, baseline, ...
    fileNames, formats, ch, labels{ch}, commentLines);
info.rawSelected = raw(ch, :)';
info.physical = sig;

end


% =========================================================================
function info = makeInfo(recName, nSig, Fs, nSamples, labels, gain, baseline, ...
    fileNames, formats, ch, chLabel, commentLines)
info = struct();
info.recordName = recName;
info.nSig = nSig;
info.Fs = Fs;
info.nSamples = nSamples;
info.channelLabels = labels;
info.gain = gain;
info.baseline = baseline;
info.fileNames = fileNames;
info.formats = formats;
info.selectedChannel = ch;
info.selectedChannelLabel = chLabel;
info.comments = commentLines;
end
