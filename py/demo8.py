from dash import Dash, html, hooks
from dash_tailwindcss_plugin import setup_tailwindcss_plugin


# 开发环境clean_after设置为False以加快热重载启动速度
# 生产环境clean_after设置为True以清理无用文件
# 系统中无node.js环境时download_node设置为True以自动下载node.js，否则应用无法启动
setup_tailwindcss_plugin(
    mode="offline",
    download_node=True,
    clean_after=True,
)


@hooks.index()
def index(index_string):
    style = "<style>@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&display=swap');body {font-family: 'Noto Sans SC', sans-serif;background-color:}\n.video-card {transition: all 0.3s ease;}\n.video-card:hover {transform: translateY(-5px);}\n.duration-badge {background: rgba(0, 0, 0, 0.7);}\n.play-icon {background: rgba(255, 255, 255, 0.9);}</style>\n"
    if "</head>" in index_string:
        index_string = index_string.replace("</head>", f"{style}</head>")
    elif "<body>" in index_string:
        index_string = index_string.replace("<body>", f"<head>\n{style}</head>\n<body>")
    else:
        index_string = f"<head>\n{style}</head>\n" + index_string

    return index_string


app = Dash(
    __name__,
    title="Dash TailwindCSS Plugin Demo8",
    external_stylesheets=[
        "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"
    ],
)


app.layout = html.Div(
    className="bg-gray-100 min-h-screen py-8",
    children=[
        html.Div(
            className="container mx-auto px-4",
            children=[
                html.H1(
                    "B站风格视频卡片",
                    className="text-3xl font-bold text-center mb-2 text-gray-800",
                ),
                html.P(
                    "使用Tailwind CSS实现", className="text-center text-gray-600 mb-8"
                ),
                html.Div(
                    className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6",
                    children=[
                        # 视频卡片 1
                        html.Div(
                            className="video-card bg-white rounded-lg overflow-hidden shadow-md cursor-pointer",
                            children=[
                                html.Div(
                                    className="relative",
                                    children=[
                                        html.Img(
                                            src="https://images.unsplash.com/photo-1611162617474-5b21e879e113?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=800&q=80",
                                            className="w-full h-40 object-cover",
                                            alt="视频封面",
                                        ),
                                        html.Div(
                                            "15:30",
                                            className="duration-badge absolute bottom-2 right-2 text-white text-xs px-1.5 py-0.5 rounded",
                                        ),
                                        html.Div(
                                            className="play-icon absolute inset-0 flex items-center justify-center opacity-0 hover:opacity-100 transition-opacity",
                                            children=[
                                                html.Div(
                                                    className="bg-white rounded-full w-12 h-12 flex items-center justify-center shadow-lg",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play text-pink-500 text-lg ml-1"
                                                        )
                                                    ],
                                                )
                                            ],
                                        ),
                                    ],
                                ),
                                html.Div(
                                    className="p-3",
                                    children=[
                                        html.H3(
                                            "【4K收藏级画质】耗时300小时！这是我拍过最美的城市风光合集",
                                            className="font-medium text-gray-800 text-sm mb-2 line-clamp-2",
                                        ),
                                        html.Div(
                                            className="flex justify-between text-xs text-gray-500 mb-2",
                                            children=[
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play-circle mr-1 text-gray-400"
                                                        ),
                                                        html.Span("128.5万"),
                                                    ],
                                                ),
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-comment-dots mr-1 text-gray-400"
                                                        ),
                                                        html.Span("3.2万"),
                                                    ],
                                                ),
                                            ],
                                        ),
                                        html.Div(
                                            className="flex items-center mt-2",
                                            children=[
                                                html.Div(
                                                    className="w-6 h-6 rounded-full overflow-hidden mr-2",
                                                    children=[
                                                        html.Img(
                                                            src="https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=100&q=80",
                                                            className="w-full h-full object-cover",
                                                            alt="UP主头像",
                                                        )
                                                    ],
                                                ),
                                                html.Span(
                                                    "摄影小王子",
                                                    className="text-xs text-gray-600",
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                            ],
                        ),
                        # 视频卡片 2
                        html.Div(
                            className="video-card bg-white rounded-lg overflow-hidden shadow-md cursor-pointer",
                            children=[
                                html.Div(
                                    className="relative",
                                    children=[
                                        html.Img(
                                            src="https://images.unsplash.com/photo-1550745165-9bc0b252726f?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=800&q=80",
                                            className="w-full h-40 object-cover",
                                            alt="视频封面",
                                        ),
                                        html.Div(
                                            "22:15",
                                            className="duration-badge absolute bottom-2 right-2 text-white text-xs px-1.5 py-0.5 rounded",
                                        ),
                                        html.Div(
                                            className="play-icon absolute inset-0 flex items-center justify-center opacity-0 hover:opacity-100 transition-opacity",
                                            children=[
                                                html.Div(
                                                    className="bg-white rounded-full w-12 h-12 flex items-center justify-center shadow-lg",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play text-pink-500 text-lg ml-1"
                                                        )
                                                    ],
                                                )
                                            ],
                                        ),
                                    ],
                                ),
                                html.Div(
                                    className="p-3",
                                    children=[
                                        html.H3(
                                            "耗时一个月制作的游戏攻略！从零开始通关《艾尔登法环》全BOSS无伤",
                                            className="font-medium text-gray-800 text-sm mb-2 line-clamp-2",
                                        ),
                                        html.Div(
                                            className="flex justify-between text-xs text-gray-500 mb-2",
                                            children=[
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play-circle mr-1 text-gray-400"
                                                        ),
                                                        html.Span("89.7万"),
                                                    ],
                                                ),
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-comment-dots mr-1 text-gray-400"
                                                        ),
                                                        html.Span("1.5万"),
                                                    ],
                                                ),
                                            ],
                                        ),
                                        html.Div(
                                            className="flex items-center mt-2",
                                            children=[
                                                html.Div(
                                                    className="w-6 h-6 rounded-full overflow-hidden mr-2",
                                                    children=[
                                                        html.Img(
                                                            src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=100&q=80",
                                                            className="w-full h-full object-cover",
                                                            alt="UP主头像",
                                                        )
                                                    ],
                                                ),
                                                html.Span(
                                                    "游戏达人秀",
                                                    className="text-xs text-gray-600",
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                            ],
                        ),
                        # 视频卡片 3
                        html.Div(
                            className="video-card bg-white rounded-lg overflow-hidden shadow-md cursor-pointer",
                            children=[
                                html.Div(
                                    className="relative",
                                    children=[
                                        html.Img(
                                            src="https://images.unsplash.com/photo-1504674900247-0877df9cc836?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=800&q=80",
                                            className="w-full h-40 object-cover",
                                            alt="视频封面",
                                        ),
                                        html.Div(
                                            "08:42",
                                            className="duration-badge absolute bottom-2 right-2 text-white text-xs px-1.5 py-0.5 rounded",
                                        ),
                                        html.Div(
                                            className="play-icon absolute inset-0 flex items-center justify-center opacity-0 hover:opacity-100 transition-opacity",
                                            children=[
                                                html.Div(
                                                    className="bg-white rounded-full w-12 h-12 flex items-center justify-center shadow-lg",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play text-pink-500 text-lg ml-1"
                                                        )
                                                    ],
                                                )
                                            ],
                                        ),
                                    ],
                                ),
                                html.Div(
                                    className="p-3",
                                    children=[
                                        html.H3(
                                            "5分钟学会！超简单家常菜教程，新手也能做出餐厅级美味",
                                            className="font-medium text-gray-800 text-sm mb-2 line-clamp-2",
                                        ),
                                        html.Div(
                                            className="flex justify-between text-xs text-gray-500 mb-2",
                                            children=[
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play-circle mr-1 text-gray-400"
                                                        ),
                                                        html.Span("45.3万"),
                                                    ],
                                                ),
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-comment-dots mr-1 text-gray-400"
                                                        ),
                                                        html.Span("8,642"),
                                                    ],
                                                ),
                                            ],
                                        ),
                                        html.Div(
                                            className="flex items-center mt-2",
                                            children=[
                                                html.Div(
                                                    className="w-6 h-6 rounded-full overflow-hidden mr-2",
                                                    children=[
                                                        html.Img(
                                                            src="https://images.unsplash.com/photo-1544005313-94ddf0286df2?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=100&q=80",
                                                            className="w-full h-full object-cover",
                                                            alt="UP主头像",
                                                        )
                                                    ],
                                                ),
                                                html.Span(
                                                    "美食小当家",
                                                    className="text-xs text-gray-600",
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                            ],
                        ),
                        # 视频卡片 4
                        html.Div(
                            className="video-card bg-white rounded-lg overflow-hidden shadow-md cursor-pointer",
                            children=[
                                html.Div(
                                    className="relative",
                                    children=[
                                        html.Img(
                                            src="https://images.unsplash.com/photo-1517077304055-6e89abbf09b0?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=800&q=80",
                                            className="w-full h-40 object-cover",
                                            alt="视频封面",
                                        ),
                                        html.Div(
                                            "12:08",
                                            className="duration-badge absolute bottom-2 right-2 text-white text-xs px-1.5 py-0.5 rounded",
                                        ),
                                        html.Div(
                                            className="play-icon absolute inset-0 flex items-center justify-center opacity-0 hover:opacity-100 transition-opacity",
                                            children=[
                                                html.Div(
                                                    className="bg-white rounded-full w-12 h-12 flex items-center justify-center shadow-lg",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play text-pink-500 text-lg ml-1"
                                                        )
                                                    ],
                                                )
                                            ],
                                        ),
                                    ],
                                ),
                                html.Div(
                                    className="p-3",
                                    children=[
                                        html.H3(
                                            "程序员必备的10个VSCode插件，让你的开发效率提升200%！",
                                            className="font-medium text-gray-800 text-sm mb-2 line-clamp-2",
                                        ),
                                        html.Div(
                                            className="flex justify-between text-xs text-gray-500 mb-2",
                                            children=[
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-play-circle mr-1 text-gray-400"
                                                        ),
                                                        html.Span("32.1万"),
                                                    ],
                                                ),
                                                html.Div(
                                                    className="flex items-center",
                                                    children=[
                                                        html.I(
                                                            className="fas fa-comment-dots mr-1 text-gray-400"
                                                        ),
                                                        html.Span("5,321"),
                                                    ],
                                                ),
                                            ],
                                        ),
                                        html.Div(
                                            className="flex items-center mt-2",
                                            children=[
                                                html.Div(
                                                    className="w-6 h-6 rounded-full overflow-hidden mr-2",
                                                    children=[
                                                        html.Img(
                                                            src="https://images.unsplash.com/photo-1566492031773-4f4e44671d66?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=100&q=80",
                                                            className="w-full h-full object-cover",
                                                            alt="UP主头像",
                                                        )
                                                    ],
                                                ),
                                                html.Span(
                                                    "代码艺术家",
                                                    className="text-xs text-gray-600",
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ],
                ),
                html.Div(
                    className="mt-12 text-center text-gray-600",
                    children=[
                        html.P("以上是使用Tailwind CSS实现的B站风格视频卡片"),
                        html.P("悬停卡片可以看到悬浮效果和播放按钮", className="mt-2"),
                    ],
                ),
            ],
        )
    ],
)

if __name__ == "__main__":
    app.run(debug=True)
