%% MATLAB homework: impulse response and rational-function poles
% Problem 1: unit-step response of an underdamped 2nd-order system (wn = 1)
% Problem 2: combine fractions and find all roots of the denominator
clear; clc;

%% ---------------- Problem 1 ----------------
syms x zeta real
assume(0 < zeta & zeta < 1)
assume(x >= 0)

wd = sqrt(1 - zeta^2);                 % damped natural frequency, wn = 1

% unit-step response exactly as given in the question
y = 1 - exp(-zeta*x)/sqrt(1 - zeta^2)*sin(wd*x + acos(zeta));

% equivalent form obtained by expanding sin(wd*x + acos(zeta))
y2 = 1 - exp(-zeta*x)*(cos(wd*x) + zeta/sqrt(1-zeta^2)*sin(wd*x));

chk = simplify(y - y2, 'Steps', 100);
fprintf('check y - y2 = %s\n', char(chk));

g = simplify(diff(y2, x), 'Steps', 100);
fprintf('\nImpulse response g(x) = dy/dx:\n');
pretty(g)

% numerical value at zeta = 0.5, x = 1
g_num = subs(g, zeta, 0.5);
fprintf('\ng(1) at zeta = 0.5 : %s\n', char(vpa(subs(g_num, x, 1), 8)));

%% ---------------- Problem 2 ----------------
syms s a
Fg = a/(s-3) - 5/(s-2) + 5/(s-1) - a/s;     % general coefficient a
[Ng, Dg] = numden(Fg);
Ng = collect(expand(Ng), s);
Dg = expand(Dg);
fprintf('\n-------------------- Problem 2 --------------------\n');
fprintf('General a :  N(s) = %s\n', char(Ng));
fprintf('             D(s) = %s\n', char(Dg));

% coefficient given in the question
F = simplify(subs(Fg, a, sym(1.6667)));
[N, D] = numden(F);
N = expand(N);
D = expand(D);

fprintf('\nWith a = 1.6667:\n');
fprintf('F(s) = %s\n', char(F));
fprintf('N(s) = %s\n', char(N));
fprintf('D(s) = %s\n', char(D));
fprintf('D(s) factorized: %s\n', char(factor(D)));

r = roots(sym2poly(D));
fprintf('\nAll roots of D(s):\n');
disp(r)

% exact coefficient a = 5/3
b = sym(5/3);
F_exact = simplify(b/(s-3) - 5/(s-2) + 5/(s-1) - b/s);
[Ne, De] = numden(F_exact);
Ne = expand(Ne);
De = expand(De);
fprintf('With a = 5/3: F(s) = %s\n', char(F_exact));
fprintf('              N(s) = %s,  D(s) = %s\n', char(Ne), char(De));

% partial-fraction check of the exact result 10/(s(s-1)(s-2)(s-3))
[rr, pp] = residue(double(Ne), sym2poly(De));
fprintf('\nresidue(10, D) gives  r  and  pole:\n');
disp([rr pp])
