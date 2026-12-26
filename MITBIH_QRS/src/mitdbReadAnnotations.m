function ann = mitdbReadAnnotations(atrPath)
%MITDBREADANNOTATIONS Read an MIT-format WFDB annotation file (.atr).
%
%   ann = mitdbReadAnnotations('...\100.atr')
%
%   ann.samples : N-by-1 annotation sample positions (WFDB 0-based)
%   ann.types   : N-by-1 numeric annotation codes
%   ann.symbols : N-by-1 cell array of annotation characters
%   ann.aux     : N-by-1 cell array of auxiliary strings
%   ann.isQrs   : logical mask of beat (QRS) annotations, matching WFDB's
%                 isqrs() definition (codes 1-13,25,30,31,34,35,38,41)
%
%   Implemented from the WFDB annotation-file specification.  The parser
%   handles SKIP/NUM/SUB/CHN/AUX control items and returns only annotations.

atrPath = char(atrPath);
if ~endsWith(lower(atrPath), '.atr')
    atrPath = [atrPath '.atr'];
end
if ~isfile(atrPath)
    error('mitdbReadAnnotations:NoFile', 'Annotation file not found: %s', atrPath);
end

fid = fopen(atrPath, 'rb');
if fid < 0
    error('mitdbReadAnnotations:Open', 'Cannot open %s', atrPath);
end
bytes = fread(fid, Inf, 'uint8=>uint8');
fclose(fid);
nBytes = numel(bytes);

maxAnn = floor(nBytes / 2) + 1;
samples = zeros(maxAnn, 1);
types = zeros(maxAnn, 1);
symbols = cell(maxAnn, 1);
aux = cell(maxAnn, 1);
count = 0;
pos = 1;
t = 0;

while pos + 1 <= nBytes
    w = double(bytes(pos)) + 256 * double(bytes(pos+1));
    pos = pos + 2;
    dt = bitand(w, 1023);
    typ = bitshift(w, -10);

    if typ == 0 && dt == 0
        break;                       % end of file
    end

    switch typ
        case 59                      % SKIP: 4-byte PDP-11 long integer
            if pos + 3 > nBytes
                break;
            end
            hi = double(bytes(pos)) + 256 * double(bytes(pos+1));
            lo = double(bytes(pos+2)) + 256 * double(bytes(pos+3));
            pos = pos + 4;
            t = t + hi * 65536 + lo;

        case 60                      % NUM
            % dt is the annotation num field; no time advance, no extra bytes

        case 61                      % SUB
            % dt is the subtype; no time advance, no extra bytes

        case 62                      % CHN
            % dt is the channel; no time advance, no extra bytes

        case 63                      % AUX string
            nAux = dt;
            if pos + nAux - 1 <= nBytes
                s = char(bytes(pos:pos+nAux-1));
                s = s(s ~= 0);
                if count > 0
                    aux{count} = s;
                end
            end
            pos = pos + nAux;
            if mod(nAux, 2) == 1
                pos = pos + 1;       % pad byte if length is odd
            end

        otherwise                    % ordinary annotation
            t = t + dt;
            count = count + 1;
            samples(count) = t;
            types(count) = typ;
            symbols{count} = typeToSymbol(typ);
            aux{count} = '';
    end
end

samples = samples(1:count);
types = types(1:count);
symbols = symbols(1:count);
aux = aux(1:count);

qrsCodes = [1:13, 25, 30, 31, 34, 35, 38, 41];

ann = struct();
ann.samples = samples;                 % 0-based, as stored in WFDB
ann.types = types;
ann.symbols = symbols;
ann.aux = aux;
ann.isQrs = ismember(types, qrsCodes);
ann.nAnnotations = count;
ann.nBeats = sum(ann.isQrs);

end


% =========================================================================
function s = typeToSymbol(t)
switch t
    case 1,  s = 'N';
    case 2,  s = 'L';
    case 3,  s = 'R';
    case 4,  s = 'a';
    case 5,  s = 'V';
    case 6,  s = 'F';
    case 7,  s = 'J';
    case 8,  s = 'A';
    case 9,  s = 'S';
    case 10, s = 'E';
    case 11, s = 'j';
    case 12, s = '/';
    case 13, s = 'Q';
    case 14, s = '~';
    case 16, s = '|';
    case 18, s = 's';
    case 19, s = 'T';
    case 20, s = '*';
    case 21, s = 'D';
    case 22, s = '"';
    case 23, s = '=';
    case 24, s = 'p';
    case 25, s = 'B';
    case 26, s = '^';
    case 27, s = 't';
    case 28, s = '+';
    case 29, s = 'u';
    case 30, s = '?';
    case 31, s = '!';
    case 32, s = '[';
    case 33, s = ']';
    case 34, s = 'e';
    case 35, s = 'n';
    case 36, s = '@';
    case 37, s = 'x';
    case 38, s = 'f';
    case 39, s = '(';
    case 40, s = ')';
    case 41, s = 'r';
    otherwise, s = '?';
end
end
