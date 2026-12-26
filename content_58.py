# -*- coding: utf-8 -*-
E58 = {
    "一、实验目的": "一、实验目的与要求",
    "四、实验结果": "四、实验结果与分析",

    "理解栅格环境中的马尔可夫决策过程和价值迭代方法，比较确定性与随机运动模型得到的策略差异。":
        "理解栅格环境下的马尔可夫决策过程与价值迭代方法，比较确定性模型和随机运动模型所得策略的差别。",
    "掌握直接配点轨迹优化的建模过程，包括状态方程、边界条件、代价函数和离散网格。":
        "掌握直接配点法轨迹优化的建模流程，包括状态方程、边界条件、代价函数与离散网格的设定。",
    "验证小车和倒立摆轨迹优化示例在 MATLAB R2024a 中的可运行性，并检查工程文件是否完整。":
        "检验小车与倒立摆轨迹优化示例在 MATLAB R2024a 下能否运行，并核查工程文件是否齐全。",
    "栅格世界把机器人所在网格作为状态，把八个方向的移动和原地停留作为动作。程序给目标位置设置正奖励、可行区域设置小惩罚、障碍设置大惩罚，并引入折扣因子反复更新状态价值。确定性模型直接采用命令动作对应的后继状态；随机模型还需要考虑向左右偏转的概率，因此其最优策略会主动避开狭窄通道。":
        "栅格世界以机器人所处的格子作为状态，以八个方向的移动和原地停留作为可选动作。程序为目标格赋予正奖励，对普通可行区域给出小幅惩罚，对障碍给出大幅惩罚，并借助折扣因子迭代更新每个状态的价值。确定性模型按命令动作直接确定后继状态；随机模型还要计入动作向左右偏转的概率，因此求出的最优策略倾向于绕开狭窄通道。",
    "OptimTraj 将连续轨迹优化问题离散成有限维非线性规划：动力学、状态与控制边界、初末状态及路径代价先写入 problem 结构，再由梯形配点等方法构造约束并调用优化器求解。小车示例以避开高代价地形为目标，倒立摆示例则以较小的控制力完成摆起。":
        "OptimTraj 把连续的轨迹优化问题离散为有限维非线性规划：先按规定格式把动力学方程、状态与控制量的边界、初末状态和运行代价写入 problem 结构，再用梯形配点等方法生成约束，交由优化器求解。小车示例的目标是在行进中尽量避开代价较高的地形，倒立摆示例则追求以较小的控制力完成摆起动作。",
    "1. 进入 P1_MDP robot grid-world 目录，在命令窗口运行 MDPgridworldExample，等待价值函数完成 200 次更新。":
        "1. 打开 P1_MDP robot grid-world 文件夹，在命令行执行 MDPgridworldExample，等待价值函数迭代满 200 次。",
    "2. 比较确定性和随机运动模型的价值分布与策略箭头，观察随机模型对窄通道的规避行为。":
        "2. 对照确定性模型与随机模型的各状态价值及策略箭头，重点观察随机模型如何回避狭窄通道。",
    "3. 进入 P2_OptimTraj -- Trajectory Optimization Library 的 demo/ok_toyCar 目录，把库根目录加入路径后运行 ok_MAIN。":
        "3. 进入 P2_OptimTraj -- Trajectory Optimization Library 下的 demo/ok_toyCar 文件夹，先把库根目录添加到搜索路径，再运行 ok_MAIN。",
    "4. 在 demo/ok_cartPole 目录运行 MAIN_minForce，检查优化求解结果、状态曲线和小车摆杆轨迹。":
        "4. 切换到 demo/ok_cartPole 文件夹执行 MAIN_minForce，查看优化结果、状态曲线以及摆杆的运动轨迹。",
    "5. 对实验五的候选入口执行 MATLAB Code Analyzer，并检查 P2_Trajectory Planning for Robot Manipulators 是否包含可运行的原始模型。":
        "5. 对本实验的各个候选入口运行 MATLAB Code Analyzer，同时确认 P2_Trajectory Planning for Robot Manipulators 中是否存在可直接运行的原始模型。",
    "图 1  MDPgridworldExample：栅格世界与价值迭代结果":
        "图 1  MDPgridworldExample 输出的栅格世界与价值迭代结果",
    "图 2  ok_MAIN：OptimTraj 小车轨迹优化结果":
        "图 2  ok_MAIN 求得的 OptimTraj 小车优化轨迹",
    "图 3  MAIN_minForce：倒立摆状态、控制量与能量变化结果":
        "图 3  MAIN_minForce 给出的倒立摆状态、控制量与能量曲线",

    "利用归一化互相关建立两幅图像之间的特征对应关系，并观察匹配约束对结果的影响。":
        "利用归一化互相关在两幅图像间建立特征对应，并观察不同匹配约束对结果的影响。",
    "掌握阈值分割、连通域标记和区域测量，以及距离正则化水平集分割的基本过程。":
        "掌握阈值分割、连通域标记与区域测量的做法，以及距离正则化水平集分割的基本流程。",
    "理解视频逐帧读取、通道均值统计、背景更新和帧差二值化的处理链条。":
        "认清视频逐帧读取、通道均值统计、背景更新与帧差二值化这一处理链条。",
    "互相关匹配在第一幅图像中选取局部特征块，并在第二幅图像的搜索窗口内寻找相关峰值；反向一致性检查用于剔除不稳定匹配，匹配向量可用于估计图像间的投影变换或光流。":
        "互相关匹配先在参考图像上截取局部特征块，再在另一幅图像的给定搜索范围内寻找响应峰值，峰值位置即为对应点；反向一致性检查用来筛除不可靠的匹配对，得到的匹配向量还可用于估计两幅图像间的投影变换或光流。",
    "阈值分割把灰度图转换为二值图，孔洞填充和连通域标记用于获得独立目标，regionprops 计算面积、周长、质心和等效直径。DRLSE 通过距离正则项维持水平集函数的数值稳定，并在边缘指示函数作用下逐步把零水平集推进到目标边界。视频示例逐帧计算灰度与 RGB 均值，并用自适应背景与当前帧之差提取运动区域。":
        "阈值分割将灰度图像变成二值图，经孔洞填充和连通域标记分离出单个目标，再由 regionprops 统计面积、周长、质心与等效直径。DRLSE 借助距离正则项保持水平集函数演化过程的数值稳定，同时依靠边缘指示函数把零水平集逐步推到目标边界附近。视频示例对每一帧分别统计灰度均值和 RGB 均值，并用自适应背景与当前帧相减来提取运动区域。",
    "1. 在 P1_Image correspondences using cross-correlation 目录运行 ok_correspDemo，依次检查默认匹配、水平搜索、反向检查、容差试验和旋转序列跟踪。":
        "1. 在 P1_Image correspondences using cross-correlation 文件夹运行 ok_correspDemo，依次查看默认匹配、水平方向搜索、反向一致性检查、容差试验和旋转序列跟踪的现象。",
    "2. 在 P2_Image Segmentation 目录运行 ok_BlobsDemo；批处理复测时仅跳过 workspace 命令和对话框，分割与测量代码保持不变。":
        "2. 在 P2_Image Segmentation 文件夹运行 ok_BlobsDemo；批量复测时只跳过 workspace 命令和弹窗，分割与测量部分保持原样。",
    "3. 在 DRLSE_v0 目录分别运行 ok_demo_1 和 ok_demo_2，观察初始轮廓、迭代过程和最终零水平集。":
        "3. 进入 DRLSE_v0 文件夹，分别运行 ok_demo_1 与 ok_demo_2，观察初始轮廓、迭代演化以及最终的零水平集。",
    "4. 在 P4_Video Processing Tutorial 目录运行 ok_ExtractMovieFrames，检查输入视频、帧数、均值曲线和背景差分结果。":
        "4. 在 P4_Video Processing Tutorial 文件夹运行 ok_ExtractMovieFrames，核对输入视频、帧数、均值曲线与背景差分输出。",
    "5. 执行 Code Analyzer，记录旧版图像与视频接口在 R2024a 中的弃用提示。":
        "5. 运行 Code Analyzer，记录旧版图像、视频接口在 R2024a 中给出的弃用提示。",
    "图 4  ok_correspDemo：迷宫图像互相关特征匹配结果":
        "图 4  ok_correspDemo 对迷宫图像做互相关特征匹配的结果",
    "图 5  ok_demo_1：DRLSE 葫芦图像最终零水平集":
        "图 5  ok_demo_1 在葫芦图像上收敛的零水平集",
    "图 6  ok_demo_2：DRLSE 细胞图像最终零水平集":
        "图 6  ok_demo_2 在细胞图像上得到的零水平集",
    "图 7  ok_ExtractMovieFrames：单帧视频读取与背景差分处理结果":
        "图 7  ok_ExtractMovieFrames 单帧读取与背景差分的处理结果",

    "掌握运动前景检测、人脸与目标特征检测以及单目标和多目标跟踪方法。":
        "掌握运动前景检测、人脸与目标特征检测，以及单目标、多目标跟踪的实现方法。",
    "利用 SURF 特征、RANSAC 和圆霍夫变换完成目标定位与圆形目标检测。":
        "借助 SURF 特征、RANSAC 和圆霍夫变换实现目标定位与圆形目标检测。",
    "通过二维绘图机器人验证符号逆解、轨迹点生成与动画绘制的组合过程。":
        "通过二维绘图机器人检验符号逆解、轨迹点生成与动画绘制之间的配合。",
    "车辆检测使用高斯混合背景模型提取运动前景，再通过形态学开运算和连通域分析得到车辆框。人脸跟踪先由级联分类器确定初始区域，再以最小特征值角点和点跟踪器更新位置；RANSAC 版本通过几何变换估计剔除离群点。彩球、细胞和多目标示例分别使用颜色分割、直方图跟踪与 Kalman 滤波。":
        "车辆检测先用高斯混合背景模型提取运动前景，再经过形态学开运算与连通域分析框出车辆。人脸跟踪由级联分类器确定初始人脸区域，然后利用最小特征值角点配合点跟踪器逐帧更新位置；RANSAC 版本则通过估计几何变换剔除误匹配点。彩球、细胞和多目标三个示例分别采用颜色分割、直方图跟踪和 Kalman 滤波。",
    "SURF 示例在目标图和场景图中提取局部特征，匹配描述子后用仿射变换估计物体位置；圆霍夫算法在梯度方向上累加可能的圆心和半径。绘图机器人根据末端点坐标求两连杆关节角，再按圆、方形、花形和螺旋点列更新机械臂与绘图轨迹。":
        "SURF 示例分别在目标图像和场景图像上提取局部特征，匹配描述子之后用仿射变换估计物体所在位置；圆霍夫算法沿梯度方向对可能的圆心与半径投票累加。绘图机器人由末端点坐标反解两连杆的关节角，再按圆形、方形、花形和螺旋形点列更新机械臂姿态与绘图轨迹。",
    "1. 在 P1_Computer Vision Made Easy Webinar Code 目录依次运行 ok_countingCars、ok_faceTrack、ok_faceTrackRANSAC 和 ok_features。":
        "1. 打开 P1_Computer Vision Made Easy Webinar Code 文件夹，依次运行 ok_countingCars、ok_faceTrack、ok_faceTrackRANSAC 与 ok_features。",
    "2. 在 Object Tracking 的 examples 与 exercises 目录运行 ok_ballTracking、ok_kalmanMultiObject 和 ok_cellTracking；再运行 ok_histTracking_ycbcr_fullTrack、ok_kalmanBallTracking 与 ok_greenBallTracking，在图像上手动框选初始目标后继续。":
        "2. 在 Object Tracking 的 examples 与 exercises 文件夹中运行 ok_ballTracking、ok_kalmanMultiObject 和 ok_cellTracking；随后运行 ok_histTracking_ycbcr_fullTrack、ok_kalmanBallTracking 与 ok_greenBallTracking，并按提示在图像上框选初始目标后继续跟踪。",
    "3. 在圆霍夫目录运行 ok_Example，检查四组测试图像的累加阵列、圆心和半径。":
        "3. 进入圆霍夫文件夹运行 ok_Example，逐组查看四幅测试图的累加阵列、圆心与半径。",
    "4. 在 P4_Drawing_robot 目录运行 ok_drawing_robot_2d_bonus，等待四种图形与空中转移轨迹完成；再运行 ok_drawing_robot_3d_bonus，在交互画布中按住鼠标绘制轨迹并松开鼠标结束输入。":
        "4. 在 P4_Drawing_robot 文件夹运行 ok_drawing_robot_2d_bonus，等四种图形及空中的转移轨迹全部画完；再运行 ok_drawing_robot_3d_bonus，在交互画布上按住鼠标拖出轨迹，松开即结束输入。",
    "5. 运行 Code Analyzer，区分实际运行异常、交互要求和弃用接口提示。":
        "5. 用 Code Analyzer 检查，把真正的运行异常、需要人工交互的提示和接口弃用警告区分开。",
    "图 8  ok_features：SURF 与 RANSAC 目标定位结果":
        "图 8  ok_features 结合 SURF 与 RANSAC 得到的目标定位结果",
    "图 9  ok_Example：圆霍夫变换圆心累加阵列结果":
        "图 9  ok_Example 中圆霍夫变换的圆心累加阵列",
    "图 10  ok_drawing_robot_2d_bonus：二维绘图机器人轨迹结果":
        "图 10  ok_drawing_robot_2d_bonus 绘出的二维轨迹",
    "图 11  ok_histTracking_ycbcr_fullTrack：YCbCr 直方图目标跟踪与置信度结果":
        "图 11  ok_histTracking_ycbcr_fullTrack 的 YCbCr 直方图跟踪与置信度",
    "图 12  ok_kalmanBallTracking：Kalman 彩球轨迹跟踪结果":
        "图 12  ok_kalmanBallTracking 对彩球轨迹的 Kalman 跟踪",
    "图 13  ok_greenBallTracking：绿色球轨迹跟踪结果":
        "图 13  ok_greenBallTracking 对绿色球的轨迹跟踪",
    "图 14  ok_drawing_robot_3d_bonus：三维绘图机器人交互绘制结果":
        "图 14  ok_drawing_robot_3d_bonus 的三维交互绘制结果",

    "掌握移动机器人地图表示、路径规划、纯跟踪控制和差速运动学仿真的基本流程。":
        "掌握移动机器人地图表示、路径规划、纯跟踪控制与差速运动学仿真的基本流程。",
    "运行 Thymio 迷宫 Simulink 模型，理解随机游走、沿墙和 Pledge 算法的模型组织。":
        "运行 Thymio 迷宫 Simulink 模型，理解随机游走、沿墙跟随和 Pledge 算法在模型中的组织方式。",
    "检查旧版 GUIDE 自主导航界面与相关辅助函数在 MATLAB R2024a 中的兼容性。":
        "检查旧版 GUIDE 自主导航界面及其辅助函数在 MATLAB R2024a 下的兼容性。",
    "差速导航示例先在占据栅格地图上膨胀障碍，再用概率路线图连接随机采样节点并搜索起点到终点的路径。Pure Pursuit 根据前视点生成线速度和角速度，差速运动学把速度转换为左右轮角速度，并通过离散积分更新机器人位姿。":
        "差速导航示例先对占据栅格地图中的障碍做膨胀处理，再用概率路线图把随机采样得到的节点连接起来，并在图上搜索起点到终点的可行路径。Pure Pursuit 依据前视点算出线速度与角速度，差速运动学再把车体速度换成左右轮角速度，经离散积分不断更新机器人位姿。",
    "Thymio 迷宫模型在 setup 脚本中读取迷宫图像与初始位置，建立机器人尺寸、传感器和速度参数，再启动 Simulink 模型。随机游走根据传感器状态产生转向动作，Pledge 算法则在保持全局方向的同时累计转角，以摆脱局部障碍。autonavigator 使用 GUIDE 界面收集起点、目标、速度和路径算法参数，再调用轨迹计算函数。":
        "Thymio 迷宫模型由 setup 脚本读入迷宫图像和初始位置，设定机器人尺寸、传感器与速度参数后启动 Simulink 模型。随机游走按传感器读数决定何时转向，Pledge 算法一边维持全局朝向一边累计转角，从而摆脱局部障碍。autonavigator 通过 GUIDE 界面输入起点、目标点、速度与路径算法等参数，然后调用轨迹计算函数完成规划。",
    "1. 进入mobileroboticssimulationtoolbox 根目录运行 ok_startMobileRoboticsSimulationToolbox，把 ok_examples、src 和 doc 加入路径。":
        "1. 进入 mobileroboticssimulationtoolbox 根目录，运行 ok_startMobileRoboticsSimulationToolbox，将 ok_examples、src 和 doc 加入搜索路径。",
    "2. 进入 ok_examples/ok_matlab 运行 ok_mrsDiffDriveNavigation，观察 PRM 路径和机器人沿路径到达目标。":
        "2. 进入 ok_examples/ok_matlab 运行 ok_mrsDiffDriveNavigation，观察 PRM 规划出的路径以及机器人沿路径驶向目标的过程。",
    "3. 进入 P2_The Pledge Algorithm - Thymio Robot Model on a Maze 目录运行 ok_setup，再启动或自动运行 Simulation_1_Random_Mouse。":
        "3. 进入 P2_The Pledge Algorithm - Thymio Robot Model on a Maze 文件夹运行 ok_setup，然后启动 Simulation_1_Random_Mouse 或让其自动运行。",
    "4. 若 Simulink 编译出现 260 字符路径错误，把整个 P2 目录复制到较短路径后重新运行。":
        "4. 如果 Simulink 编译时报出路径超过 260 字符的错误，就把整个 P2 文件夹复制到更短的路径下再运行。",
    "5. 进入 P3_Autonomous Navigation/autonavigator 目录运行 autonavigator，检查 GUIDE 界面初始化和参数默认值。":
        "5. 进入 P3_Autonomous Navigation/autonavigator 文件夹运行 autonavigator，检查 GUIDE 界面的初始化情况和各参数默认值。",
    "图 15  ok_mrsDiffDriveNavigation：概率路线图与差速机器人规划路径":
        "图 15  ok_mrsDiffDriveNavigation 的概率路线图与差速机器人路径",
}

T58 = {
    (0, 0, 0): "测试项",
    (0, 0, 1): "运行状态",
    (0, 1, 2): "价值迭代满 200 次，输出世界、奖励、价值函数以及两套策略图",
    (0, 2, 2): "梯形配点共 15 个网格点，解得的终止时间为 4.126974 s",
    (0, 3, 2): "MAIN_minForce 求解成功，输出状态、控制量与轨迹图",
    (0, 4, 2): "该文件夹中只有 work 与 slprj 缓存，未找到 .slx 或 .m 源模型",
    (1, 0, 0): "功能模块",
    (1, 0, 1): "运行状态",
    (1, 1, 2): "主脚本运行完成并输出 5 幅图；脚本退出后对象已无可用特征，补充检查时提示 No valid features available",
    (1, 2, 2): "在无桌面环境下复测，检出 10 个目标，分割与测量共耗时 6.373 s",
    (1, 3, 2): "gourd 与 twocells 两个示例均运行完毕，最终水平集取值范围分别为 [-1.878847, 2.117090] 与 [-2.196426, 2.546709]",
    (1, 4, 2): "目录中缺少 rhinos.avi，改用仅含 1 帧的 NewRhinos.avi 后处理流程可以走通，但无法复现教程中的多帧效果",
    (2, 0, 0): "测试项",
    (2, 0, 1): "运行状态",
    (2, 1, 2): "车辆计数、基于点跟踪的人脸跟踪和 RANSAC 人脸跟踪均顺利运行",
    (2, 2, 2): "获得 99 对初始匹配、24 对可靠内点，场景中的目标书籍被准确定位",
    (2, 3, 2): "彩球跟踪、多目标 Kalman 跟踪和细胞跟踪均正常完成",
    (2, 4, 2): "最后一组测试图像中共检出 6 个圆",
    (2, 5, 2): "方形、圆形、螺旋和花形轨迹绘制完毕，机械臂回到初始位置",
    (2, 6, 2): "直方图、Kalman 彩球、绿色球及三维绘图均已完成人工框选或绘制，结果有效",
    (3, 0, 0): "功能模块",
    (3, 0, 1): "运行状态",
    (3, 1, 2): "共规划出 7 个路径点，最终位姿为 [11.254849, 11.108813, 7.858478]，停在 [11, 11] 附近",
    (3, 2, 2): "在短路径副本上完成仿真，虽出现 Data Store 读写顺序与空视频文件警告，但没有致命异常",
    (3, 3, 2): "autonavigator 的 GUIDE 界面成功创建，并返回有效图形句柄",
    (3, 4, 2): "Code Analyzer 未在候选入口中发现语法错误；耗时较长的动画示例未逐个运行",
}
