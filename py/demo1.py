from dash import Dash, html
from dash_tailwindcss_plugin import setup_tailwindcss_plugin


# 开发环境clean_after设置为False以加快热重载启动速度
# 生产环境clean_after设置为True以清理无用文件
# 系统中无node.js环境时download_node设置为True以自动下载node.js，否则应用无法启动
setup_tailwindcss_plugin(
    mode="offline",
    download_node=True,
    clean_after=False,
    tailwind_theme_config={
        "maxHeight": {
            116: "29rem",
        },
        "height": {
            116: "29rem",
        },
        "minHeight": {
            33: "8.125rem",
        },
    },
)


app = Dash(__name__, title="Dash TailwindCSS Plugin Demo1")


app.layout = html.Section(
    html.Section(
        [
            html.Article(
                [
                    html.H1(
                        "One small step for man one giant leap for mankind",
                        className="mt-5 text-2xl md:text-3xl font-light leading-snug min-h-33",
                    ),
                    html.Div(
                        [
                            html.Span("Moonlanding - ", className="text-xl"),
                            html.Span("Neil Armstrong", className="font-bold text-xl"),
                        ],
                        className="mt-20",
                    ),
                    html.Div(
                        [
                            html.Span("Story", className="p-3 pl-0 font-bold"),
                            html.Span(
                                "Paid Membership",
                                className="p-3  border-2 border-gray-500 rounded-md text-base hover:bg-black hover:border-gray-200 cursor-pointer hover:text-white",
                            ),
                        ],
                        className="mt-16 flex justify-between",
                    ),
                ],
                className="p-10 min-h-116 max-w-xl w-full bg-gray-200 rounded-xl text-gray-600 transform duration-500 hover:-translate-y-1 cursor-pointer",
            ),
            html.Article(
                html.Div(
                    [
                        html.H1(
                            "One small step for man one giant leap for mankind",
                            className="mt-5 text-3xl text-gray-100 leading-snug  min-h-33",
                        ),
                        html.Div(
                            [
                                html.Span("Moonlanding - ", className="text-xl"),
                                html.Span(
                                    "Neil Armstrong", className="font-bold text-xl"
                                ),
                            ],
                            className="mt-20",
                        ),
                        html.Div(
                            [
                                html.Span("Travel", className="p-3 pl-0 font-bold"),
                                html.Span(
                                    "Paid Membership",
                                    className="p-3  border-2 border-gray-200 rounded-md text-base hover:bg-gray-200 hover:border-gray-200 cursor-pointer hover:text-black",
                                ),
                            ],
                            className="mt-16 flex justify-between",
                        ),
                    ],
                    className="bg-black bg-opacity-60 p-10 rounded-xl h-full",
                ),
                className="min-h-116 bg-orange-600 max-w-xl w-full rounded-xl text-gray-100 bg-cover bg-center transform duration-500 hover:-translate-y-1 cursor-pointer",
                style={
                    "backgroundImage": "url(https://images.unsplash.com/photo-1614527333177-d27e9e29ff98?ixid=MXwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHw%3D&ixlib=rb-1.2.1&auto=format&fit=crop&w=950&q=80)"
                },
            ),
            html.Article(
                [
                    html.H1(
                        "One small step for man one giant leap for mankind",
                        className="mt-5 text-5xl font-light text-gray-100 leading-snug  min-h-33",
                    ),
                    html.Div(
                        [
                            html.Span("Moonlanding - ", className="text-xl"),
                            html.Span("Neil Armstrong", className="font-bold text-xl"),
                        ],
                        className="mt-20",
                    ),
                    html.Div(
                        [
                            html.Span("Quotes", className="p-3 pl-0 font-bold"),
                            html.Span(
                                "Paid Membership",
                                className="p-3  border-2 border-gray-200 rounded-md text-base hover:bg-gray-200 hover:border-gray-200 cursor-pointer hover:text-black",
                            ),
                        ],
                        className="mt-16 flex justify-between",
                    ),
                ],
                className="p-10 min-h-116 max-w-3xl w-full bg-purple-600 rounded-xl text-gray-100 xl:col-span-2 transform duration-500 hover:-translate-y-1 cursor-pointer",
            ),
            html.Article(
                [
                    html.H1(
                        "One small step for man one giant leap for mankind",
                        className="mt-5 text-4xl text-gray-100 leading-snug  min-h-33",
                    ),
                    html.Div(
                        [
                            html.Span("Moonlanding - ", className="text-xl"),
                            html.Span("Neil Armstrong", className="font-bold text-xl"),
                        ],
                        className="mt-20",
                    ),
                    html.Div(
                        [
                            html.Span("Travel Guide", className="p-3 pl-0 font-bold"),
                            html.Span(
                                "Paid Membership",
                                className="p-3 px-5 bg-gray-200  rounded-md text-base hover:bg-orange-600 cursor-pointer hover:text-white text-black",
                            ),
                        ],
                        className="mt-16 flex justify-between",
                    ),
                ],
                className="p-10 min-h-116 max-w-3xl w-full rounded-xl text-gray-100 xl:col-span-2 bg-center bg-cover transform duration-500 hover:-translate-y-1 cursor-pointer",
                style={
                    "backgroundImage": "url(https://images.unsplash.com/photo-1559827291-72ee739d0d9a?ixid=MXwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHw%3D&ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80)"
                },
            ),
            html.Article(
                [
                    html.H1(
                        "One small step for man one giant leap for mankind",
                        className="mt-5 text-3xl text-gray-100 leading-snug  min-h-33",
                    ),
                    html.Div(
                        [
                            html.Span("Moonlanding - ", className="text-xl"),
                            html.Span("Neil Armstrong", className="font-bold text-xl"),
                        ],
                        className="mt-20",
                    ),
                    html.Div(
                        [
                            html.Span("Story", className="p-3 pl-0"),
                            html.Span(
                                "Paid Membership",
                                className="p-3  border-2 border-gray-200 rounded-md text-base hover:bg-gray-200 hover:border-gray-200 cursor-pointer hover:text-black",
                            ),
                        ],
                        className="mt-16 flex justify-between",
                    ),
                ],
                className="p-10 min-h-116 max-w-xl w-full bg-cyan-600 rounded-xl text-gray-100 transform duration-500 hover:-translate-y-1 cursor-pointer",
            ),
            html.Article(
                [
                    html.H1(
                        "One small step for man one giant leap for mankind",
                        className="mt-10 text-3xl text-gray-100 leading-snug  min-h-33",
                    ),
                    html.Div(
                        [
                            html.Span("Moonlanding - ", className="text-xl"),
                            html.Span("Neil Armstrong", className="font-bold text-xl"),
                        ],
                        className="mt-24",
                    ),
                    html.Div(
                        [
                            html.Span("Story", className="p-3 pl-0"),
                            html.Span(
                                "Paid Membership",
                                className="p-3  border-2 border-gray-200 rounded-md text-base hover:bg-gray-200 hover:border-gray-200 cursor-pointer hover:text-black",
                            ),
                        ],
                        className="mt-4 flex justify-between",
                    ),
                ],
                className="flex flex-col-reverse p-10 min-h-116 max-w-xl w-full bg-orange-600 rounded-xl text-gray-100 transform duration-500 hover:-translate-y-1 cursor-pointer",
            ),
        ],
        className="p-5 md:p-0 grid grid-cols-1 sm:grid-cols-2 md:grid-cols-2 xl:grid-cols-3 2xl:grid-cols-4 gap-10",
    ),
    className="container mx-auto p-10 md:py-20 px-0 md:p-10 md:px-0",
)


if __name__ == "__main__":
    app.run(debug=True)
