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
    style = "<style>@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700&display=swap');body {font-family: 'Noto Sans SC', sans-serif;background-color: #f5f5f5;padding: 20px;}\n.card-hover:hover {transform: translateY(-5px);transition: all 0.3s ease;}</style>\n"
    if '</head>' in index_string:
        index_string = index_string.replace('</head>', f'{style}</head>')
    elif '<body>' in index_string:
        index_string = index_string.replace('<body>', f'<head>\n{style}</head>\n<body>')
    else:
        index_string = f'<head>\n{style}</head>\n' + index_string

    return index_string



app = Dash(
    __name__,
    title="Dash TailwindCSS Plugin Demo7",
    external_stylesheets=[
        "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"
    ],
)


app.layout = html.Div(
    className="bg-gray-100 flex justify-center items-center min-h-screen",
    children=[
        html.Div(
            className="max-w-sm w-full",
            children=[
                # 小红书风格博客卡片
                html.Div(
                    className="bg-white rounded-xl shadow-md overflow-hidden card-hover",
                    children=[
                        # 图片区域
                        html.Div(
                            className="relative",
                            children=[
                                html.Img(
                                    src="https://images.unsplash.com/photo-1551963831-b3b1ca40c98e?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1000&q=80",
                                    className="w-full h-48 object-cover",
                                    alt="博客封面图",
                                ),
                                # 标签
                                html.Div(
                                    className="absolute top-3 left-3",
                                    children=[
                                        html.Span(
                                            "热门",
                                            className="bg-red-500 text-white text-xs px-2 py-1 rounded-full",
                                        )
                                    ],
                                ),
                            ],
                        ),
                        # 内容区域
                        html.Div(
                            className="p-4",
                            children=[
                                # 标题
                                html.H3(
                                    "探索城市角落：发现隐藏在城市中的小众咖啡馆与文艺书店",
                                    className="text-lg font-bold text-gray-800 mb-2 line-clamp-2",
                                ),
                                # 描述
                                html.P(
                                    "在这个快节奏的城市生活中，我发现了这些隐藏在角落的宝藏店铺，每一家都有独特的故事和氛围，值得你花一个下午去探索。",
                                    className="text-gray-600 text-sm mb-4 line-clamp-2",
                                ),
                                # 用户信息
                                html.Div(
                                    className="flex items-center mb-4",
                                    children=[
                                        html.Img(
                                            src="https://images.unsplash.com/photo-1494790108755-2616b612b786?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=100&q=80",
                                            className="w-8 h-8 rounded-full object-cover",
                                            alt="用户头像",
                                        ),
                                        html.Div(
                                            className="ml-2",
                                            children=[
                                                html.P(
                                                    "旅行小达人",
                                                    className="text-sm font-medium text-gray-800",
                                                ),
                                                html.P(
                                                    "2小时前",
                                                    className="text-xs text-gray-500",
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                                # 互动区域
                                html.Div(
                                    className="flex justify-between text-gray-500 border-t pt-3",
                                    children=[
                                        html.Div(
                                            className="flex items-center",
                                            children=[
                                                html.I(className="far fa-heart mr-1"),
                                                html.Span("1.2k", className="text-xs"),
                                            ],
                                        ),
                                        html.Div(
                                            className="flex items-center",
                                            children=[
                                                html.I(className="far fa-comment mr-1"),
                                                html.Span("356", className="text-xs"),
                                            ],
                                        ),
                                        html.Div(
                                            className="flex items-center",
                                            children=[
                                                html.I(
                                                    className="far fa-bookmark mr-1"
                                                ),
                                                html.Span("收藏", className="text-xs"),
                                            ],
                                        ),
                                        html.Div(
                                            className="flex items-center",
                                            children=[
                                                html.I(className="fas fa-share mr-1"),
                                                html.Span("分享", className="text-xs"),
                                            ],
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ],
                ),
                # 提示信息
                html.Div(
                    className="mt-8 text-center text-gray-500 text-sm",
                    children=[
                        html.P("以上是一个小红书风格的博客卡片实现"),
                        html.P("悬停卡片可以看到悬浮效果", className="mt-2"),
                    ],
                ),
            ],
        )
    ],
)


if __name__ == "__main__":
    app.run(debug=True)
