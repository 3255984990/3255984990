%% RLC series circuit: symbolic modelling, transfer function, step responses
%  v_in(t) is the input, v_C(t) (voltage across C) is the output.
clear; clc; close all;

%% ---------- (1) KVL -> G(s) ----------
syms R L C s Vc Vin real
assume(R > 0 & L > 0 & C > 0)

I  = C*s*Vc;                          % capacitor current in the s-domain
kvl = R*I + L*s*I + Vc == Vin;        % KVL: v_R + v_L + v_C = v_in
G  = simplify(solve(kvl, Vc)/Vin);
fprintf('G(s) = %s\n', char(G));

%% ---------- (2) standard second-order parameters ----------
wn   = 1/sqrt(L*C);
zeta = (R/2)*sqrt(C/L);
Gstd = wn^2/(s^2 + 2*zeta*wn*s + wn^2);
fprintf('G - Gstd = %s\n', char(simplify(G - Gstd)));
fprintf('wn = %s\n', char(wn));
fprintf('zeta = %s\n', char(zeta));

%% ---------- (3) L = C = 1, unit-step response ----------
syms t real
assume(t >= 0)
G1 = simplify(subs(G, [L C], [1 1]));     % 1/(s^2 + R*s + 1)
fprintf('\nWith L = C = 1: G(s) = %s\n', char(G1));

syms zeta
assume(0 < zeta & zeta < 1)
y_under = simplify(ilaplace(1/(s*(s^2 + 2*zeta*s + 1)), s, t));
fprintf('general underdamped step response:\n  %s\n', char(y_under));

%% ---------- (4) three damping cases ----------
cases = [0.2 1 2];
ys = cell(1, numel(cases));
for k = 1:numel(cases)
    z  = cases(k);
    Rv = 2*z;                              % zeta = R/2 with L = C = 1
    Gk = simplify(subs(G1, R, Rv));
    ys{k} = simplify(ilaplace(Gk/s, s, t));
    fprintf('\nzeta = %.1f  ->  R = %.1f ohm\n', z, Rv);
    fprintf('  vC(t) = %s\n', char(ys{k}));
end

%% ---------- (5) plot ----------
fig = figure('Color', 'w', 'Units', 'centimeters', 'Position', [2 2 16 10]);
hold on; grid on; box on;
cols = [0 0.35 0.75; 0.85 0.33 0.10; 0.20 0.55 0.20];
for k = 1:numel(cases)
    fplot(ys{k}, [0 14], 'LineWidth', 1.5, 'Color', cols(k, :));
end
yline(1, '--', 'Color', [0.4 0.4 0.4], 'LineWidth', 0.9);
xlabel('t / s'); ylabel('v_C(t) / V');
xlim([0 14]); ylim([0 1.8]);
legend({'\zeta = 0.2 (R = 0.4 \Omega)', '\zeta = 1 (R = 2 \Omega)', ...
        '\zeta = 2 (R = 4 \Omega)'}, 'Location', 'southeast');
title('Unit-step response of the RLC circuit (L = 1 H, C = 1 F)');
exportgraphics(fig, 'rlc_step.png', 'Resolution', 300);
disp('figure saved');
