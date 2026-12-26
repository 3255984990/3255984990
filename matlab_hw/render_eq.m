function render_eq(tex, fname, fs)
%RENDER_EQ  Render a LaTeX equation to a PNG using MATLAB's latex interpreter.
if nargin < 3, fs = 22; end
fig = figure('Color', 'w', 'Visible', 'off', 'Units', 'pixels', ...
             'Position', [100 100 1400 320]);
ax = axes('Parent', fig, 'Position', [0 0 1 1]);
axis(ax, 'off');
text(0.5, 0.5, tex, 'Interpreter', 'latex', 'FontSize', fs, ...
     'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
exportgraphics(fig, fname, 'Resolution', 300);
close(fig);
end
