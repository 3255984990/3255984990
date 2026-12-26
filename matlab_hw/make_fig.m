clear; clc; close all;

syms x
zeta = 0.5;
wd = sqrt(1 - zeta^2);

y = 1 - exp(-zeta*x)/sqrt(1 - zeta^2)*sin(wd*x + acos(zeta));
g = simplify(diff(y, x));

fig = figure('Color', 'w', 'Units', 'centimeters', 'Position', [2 2 16 11]);

subplot(2, 1, 1);
fplot(y, [0 10], 'LineWidth', 1.4, 'Color', [0 0.35 0.75]);
grid on; box on;
xlabel('x'); ylabel('y(x)');
title('Unit-step response  (\zeta = 0.5)');
ylim([0 1.35]);

subplot(2, 1, 2);
fplot(g, [0 10], 'LineWidth', 1.4, 'Color', [0.75 0.2 0.1]);
grid on; box on;
xlabel('x'); ylabel('g(x)');
title('Unit-impulse response  g(x) = dy/dx');
ylim([-0.2 0.7]);

exportgraphics(fig, 'fig1.png', 'Resolution', 300);
disp('figure saved');


