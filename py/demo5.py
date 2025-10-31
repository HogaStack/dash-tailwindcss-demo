from dash import Dash, html
from dash_tailwindcss_plugin import setup_tailwindcss_plugin


# 开发环境clean_after设置为False以加快热重载启动速度
# 生产环境clean_after设置为True以清理无用文件
# 系统中无node.js环境时download_node设置为True以自动下载node.js，否则应用无法启动
setup_tailwindcss_plugin(
    mode="offline",
    download_node=True,
    clean_after=True,
    tailwind_theme_config={
        "minHeight": {
            150: "37.5rem",
        },
    },
)


app = Dash(__name__, title="Dash TailwindCSS Plugin Demo5")


app.layout = html.Section(
    className="container mx-auto p-10 md:py-20 px-0 md:p-20 md:px-0 antialiased",
    children=[
        html.Section(
            className="grid lg:grid-cols-2 2xl:grid-cols-3 grid-cols-1 gap-40",
            children=[
                html.Article(
                    className="mx-auto max-w-sm shadow-xl bg-cover bg-center min-h-150 transform duration-500 hover:-translate-y-2 cursor-pointer group",
                    style={
                        "backgroundImage": "url(https://images.pexels.com/photos/3299386/pexels-photo-3299386.jpeg?auto=compress&cs=tinysrgb&dpr=1&w=900)"
                    },
                    children=[
                        html.Div(
                            className="bg-black bg-opacity-20 min-h-150 px-10 flex flex-wrap flex-col pt-96 hover:bg-opacity-75 transform duration-300",
                            children=[
                                html.H1(
                                    "On A Day Like Today",
                                    className="text-white text-3xl mb-5 transform translate-y-20 group-hover:translate-y-0 duration-300",
                                ),
                                html.Div(
                                    className="w-16 h-2 bg-yellow-500 rounded-full mb-5 transform translate-y-20 group-hover:translate-y-0 duration-300"
                                ),
                                html.P(
                                    "Lorem ipsum dolor sit amet consectetur adipisicing elit. Maxime, beatae!",
                                    className="opacity-0 text-white text-xl group-hover:opacity-80 transform duration-500",
                                ),
                            ],
                        )
                    ],
                ),
                html.Article(
                    className="mx-auto max-w-sm shadow-xl bg-cover bg-center min-h-150 transform duration-500 hover:-translate-y-2 cursor-pointer group",
                    style={
                        "backgroundImage": "url(https://images.pexels.com/photos/3325720/pexels-photo-3325720.jpeg?auto=compress&cs=tinysrgb&dpr=1&w=500)"
                    },
                    children=[
                        html.Div(
                            className="bg-black bg-opacity-20 min-h-150 px-10 flex flex-wrap flex-col pt-96 hover:bg-opacity-75 transform duration-300",
                            children=[
                                html.H1(
                                    "The Illusionist",
                                    className="text-white text-3xl mb-5 transform translate-y-20 group-hover:translate-y-0 duration-300",
                                ),
                                html.Div(
                                    className="w-16 h-2 bg-orange-500 rounded-full mb-5 transform translate-y-20 group-hover:translate-y-0 duration-300"
                                ),
                                html.P(
                                    "Lorem ipsum dolor sit amet consectetur adipisicing elit. Maxime, beatae!",
                                    className="opacity-0 text-white text-xl group-hover:opacity-80 transform duration-500",
                                ),
                            ],
                        )
                    ],
                ),
                html.Article(
                    className="mx-auto max-w-sm shadow-xl bg-cover bg-center min-h-150 transform duration-500 hover:-translate-y-2 cursor-pointer group",
                    style={
                        "backgroundImage": "url(https://images.pexels.com/photos/3304855/pexels-photo-3304855.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=750&w=1260)"
                    },
                    children=[
                        html.Div(
                            className="bg-black bg-opacity-20 min-h-150 px-10 flex flex-wrap flex-col pt-96 hover:bg-opacity-75 transform duration-300",
                            children=[
                                html.H1(
                                    "Loneliness Within",
                                    className="text-white text-3xl mb-5 transform translate-y-20 group-hover:translate-y-0 duration-300",
                                ),
                                html.Div(
                                    className="w-16 h-2 bg-red-500 rounded-full mb-5 transform translate-y-20 group-hover:translate-y-0 duration-300"
                                ),
                                html.P(
                                    "Lorem ipsum dolor sit amet consectetur adipisicing elit. Maxime, beatae!",
                                    className="opacity-0 text-white text-xl group-hover:opacity-80 transform duration-500",
                                ),
                            ],
                        )
                    ],
                ),
            ],
        ),
        html.P(
            [
                "Images by: ",
                html.A(
                    "João Cabral",
                    href="https://www.pexels.com/@joao-cabral-1723948",
                    target="_blank",
                ),
            ],
            className="text-sm leading-relaxed text-gray-400 mt-10 text-center",
        ),
    ],
)


if __name__ == "__main__":
    app.run(debug=True)
