% 稀疏点云 -> 增强点云 演示（对应开题报告图4：目标效果）
% 造一个"车形"物体（车身+驾驶舱两个长方体），分别生成稀疏/稠密两组点云
clear; clc; close all;
rng(7);

body  = [0 2.2; 0 1; 0 1.0];    % 车身
cabin = [0.6 1.6; 0 1; 1.0 1.6]; % 驾驶舱

P_sparse = [sample_surface(body, 90, 0.06);  sample_surface(cabin, 40, 0.06)];   % 稀疏+噪声
P_dense  = [sample_surface(body, 1100, 0.012); sample_surface(cabin, 450, 0.012)]; % 稠密+低噪

figure('Color','w','Position',[60 60 1060 480]);
subplot(1,2,1);
scatter3(P_sparse(:,1), P_sparse(:,2), P_sparse(:,3), 28, 'r', 'filled');
title('原始点云（稀疏、含噪）', 'FontSize', 11);
xlabel('x'); ylabel('y'); zlabel('z'); grid on; axis equal; view(38,24); xlim([-0.5 2.7]);

subplot(1,2,2);
scatter3(P_dense(:,1), P_dense(:,2), P_dense(:,3), 6, 'b', 'filled');
title('增强后点云（稠密、规整）', 'FontSize', 11);
xlabel('x'); ylabel('y'); zlabel('z'); grid on; axis equal; view(38,24); xlim([-0.5 2.7]);

exportgraphics(gcf, 'C:/Users/Administrator/Documents/deepseek-harness/default-workspace/matlab/pointcloud_enhance.png', 'Resolution', 150);
fprintf('sparse points = %d, dense points = %d\n', size(P_sparse,1), size(P_dense,1));
disp('pointcloud_enhance.png saved');

function P = sample_surface(box, n, noise)
    P = zeros(n,3);
    for i = 1:n
        p = [box(1,1)+rand*(box(1,2)-box(1,1));
             box(2,1)+rand*(box(2,2)-box(2,1));
             box(3,1)+rand*(box(3,2)-box(3,1))];
        face = randi(3); side = randi(2);
        p(face) = box(face,side);
        P(i,:) = p' + noise*randn(1,3);
    end
end
