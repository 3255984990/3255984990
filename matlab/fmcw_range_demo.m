% FMCW 毫米波雷达测距演示（第一步：认识"成像"的第一维——距离）
% 原理：雷达发射线性调频信号(FMCW)，目标回波与发射信号混频后得到一个"差频"，
%       差频的频率正比于目标距离，做一次 FFT 就能把不同距离的目标分开。
clear; clc; close all;

c = 3e8;            % 光速 (m/s)
B = 4e9;            % 扫频带宽 4 GHz  -> 距离分辨率 c/(2B) ≈ 3.75 cm
T = 40e-6;          % 单个 chirp 时长 40 us
fs = 20e6;          % 采样率 20 MHz
N = round(T*fs);    % 一个 chirp 的采样点数

% 场景里的三个目标（不同距离 = 场景里不同位置的散射点）
targets = [3.0; 6.5; 11.0];   % 距离 (m)
amps    = [1.0; 0.7; 0.45];   % 回波强弱

t = (0:N-1)/fs;
s = zeros(1,N);
for k = 1:numel(targets)
    f_beat = 2*B*targets(k)/(c*T);            % 该目标的差频
    s = s + amps(k)*exp(1j*2*pi*f_beat*t);    % 叠加回波
end
s = s + 0.02*(randn(1,N)+1j*randn(1,N));      % 加噪声

% FFT 测距
Nfft = 4*N;
S = fft(s, Nfft);
R_axis = (0:Nfft-1)/Nfft*fs * c*T/(2*B);     % 频率轴 -> 距离轴
S_dB = 20*log10(abs(S)/max(abs(S)) + eps);

figure('Color','w','Position',[80 80 1000 460]);
plot(R_axis, S_dB, 'b', 'LineWidth', 1.2); grid on;
xlabel('距离 (m)'); ylabel('幅度 (dB)');
title('FMCW 毫米波雷达测距：三个目标在距离谱上分开');
xlim([0 15]); ylim([-60 5]);
exportgraphics(gcf, 'C:/Users/Administrator/Documents/deepseek-harness/default-workspace/matlab/fmcw_range_demo.png', 'Resolution', 150);

% 用 findpeaks 找局部峰（避免最强目标的旁瓣干扰）
[pks, locs] = findpeaks(S_dB, 'MinPeakHeight', -25, 'MinPeakDistance', 80);
[~, order] = sort(pks, 'descend');
top = min(3, numel(order));
det = sort(R_axis(locs(order(1:top))));
fprintf('detected ranges = %.2f  %.2f  %.2f (true: 3.0 6.5 11.0)\n', det);
disp('fmcw_range_demo.png saved');
