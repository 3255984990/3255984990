clear; clc;
d = 'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\matlab_hw\eq';
if ~exist(d, 'dir'), mkdir(d); end

tests = {
 'y(t)=1-\frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin\!\left(\omega_n\sqrt{1-\zeta^2}\,t+\cos^{-1}\zeta\right)'
 'g(t)=\frac{dy}{dt}=\frac{\omega_n}{\sqrt{1-\zeta^2}}\,e^{-\zeta\omega_n t}\sin\!\left(\omega_n\sqrt{1-\zeta^2}\,t\right),\quad t\geq 0'
 'F(s)=\frac{1.667}{s-3}-\frac{5}{s-2}+\frac{5}{s-1}-\frac{1.667}{s}'
};

for k = 1:numel(tests)
    render_eq(tests{k}, fullfile(d, sprintf('test%d.png', k)), 22);
end
disp('done');
