from dash import Dash, html
from dash_tailwindcss_plugin import setup_tailwindcss_plugin


# 开发环境clean_after设置为False以加快热重载启动速度
# 生产环境clean_after设置为True以清理无用文件
# 系统中无node.js环境时download_node设置为True以自动下载node.js，否则应用无法启动
setup_tailwindcss_plugin(
    mode="offline",
    download_node=True,
    clean_after=True,
)


app = Dash(__name__, title="Dash TailwindCSS Plugin Demo6")


app.layout = html.Section(
    className="container mx-auto p-10 md:py-20 px-0 md:p-10 md:px-0",
    children=[
        html.Section(
            className="relative px-10 md:p-0 transform duration-500 hover:shadow-2xl cursor-pointer hover:-translate-y-1",
            children=[
                html.Img(
                    src="https://images.pexels.com/photos/5990153/pexels-photo-5990153.jpeg?auto=compress&cs=tinysrgb&dpr=3&h=750&w=1860",
                    alt="",
                    className="xl:max-w-6xl",
                ),
                html.Div(
                    className="content bg-white p-2 pt-8 md:p-12 pb-12 lg:max-w-lg w-full lg:absolute top-48 right-5",
                    children=[
                        html.Div(
                            className="flex justify-between font-bold text-sm",
                            children=[
                                html.P("Product Review"),
                                html.P("17th March, 2021", className="text-gray-400"),
                            ],
                        ),
                        html.H2(
                            "Coffee From Heaven",
                            className="text-3xl font-semibold mt-4 md:mt-10",
                        ),
                        html.P(
                            "Lorem ipsum dolor sit amet consectetur adipisicing elit. Autem aperiam nulla cupiditate saepe sed quis veritatis minus rem adipisci aliquid.",
                            className="my-3 text-justify font-medium text-gray-700 leading-relaxed",
                        ),
                        html.Button(
                            "Read More",
                            className="mt-2 md:mt-5 p-3 px-5 bg-black text-white font-bold text-sm hover:bg-purple-800",
                        ),
                    ],
                ),
            ],
        )
    ],
)


if __name__ == "__main__":
    app.run(debug=True)
