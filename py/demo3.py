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


app = Dash(__name__, title="Dash TailwindCSS Plugin Demo3")


app.layout = html.Div(
    [
        html.Div(
            className="bg-white py-24 sm:py-32",
            children=[
                html.Div(
                    className="mx-auto grid max-w-7xl gap-20 px-6 lg:px-8 xl:grid-cols-3",
                    children=[
                        html.Div(
                            className="max-w-xl",
                            children=[
                                html.H2(
                                    "Meet our leadership",
                                    className="text-pretty text-3xl font-semibold tracking-tight text-gray-900 sm:text-4xl",
                                ),
                                html.P(
                                    "We're a dynamic group of individuals who are passionate about what we do and dedicated to delivering the best results for our clients.",
                                    className="mt-6 text-lg/8 text-gray-600",
                                ),
                            ],
                        ),
                        html.Ul(
                            role="list",
                            className="grid gap-x-8 gap-y-12 sm:grid-cols-2 sm:gap-y-16 xl:col-span-2",
                            children=[
                                html.Li(
                                    children=[
                                        html.Div(
                                            className="flex items-center gap-x-6",
                                            children=[
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-16 rounded-full outline outline-1 -outline-offset-1 outline-black/5",
                                                ),
                                                html.Div(
                                                    children=[
                                                        html.H3(
                                                            "Leslie Alexander",
                                                            className="text-base/7 font-semibold tracking-tight text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Co-Founder / CEO",
                                                            className="text-sm/6 font-semibold text-indigo-600",
                                                        ),
                                                    ]
                                                ),
                                            ],
                                        )
                                    ]
                                ),
                                html.Li(
                                    children=[
                                        html.Div(
                                            className="flex items-center gap-x-6",
                                            children=[
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1519244703995-f4e0f30006d5?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-16 rounded-full outline outline-1 -outline-offset-1 outline-black/5",
                                                ),
                                                html.Div(
                                                    children=[
                                                        html.H3(
                                                            "Michael Foster",
                                                            className="text-base/7 font-semibold tracking-tight text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Co-Founder / CTO",
                                                            className="text-sm/6 font-semibold text-indigo-600",
                                                        ),
                                                    ]
                                                ),
                                            ],
                                        )
                                    ]
                                ),
                                html.Li(
                                    children=[
                                        html.Div(
                                            className="flex items-center gap-x-6",
                                            children=[
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-16 rounded-full outline outline-1 -outline-offset-1 outline-black/5",
                                                ),
                                                html.Div(
                                                    children=[
                                                        html.H3(
                                                            "Dries Vincent",
                                                            className="text-base/7 font-semibold tracking-tight text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Business Relations",
                                                            className="text-sm/6 font-semibold text-indigo-600",
                                                        ),
                                                    ]
                                                ),
                                            ],
                                        )
                                    ]
                                ),
                                html.Li(
                                    children=[
                                        html.Div(
                                            className="flex items-center gap-x-6",
                                            children=[
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1517841905240-472988babdf9?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-16 rounded-full outline outline-1 -outline-offset-1 outline-black/5",
                                                ),
                                                html.Div(
                                                    children=[
                                                        html.H3(
                                                            "Lindsay Walton",
                                                            className="text-base/7 font-semibold tracking-tight text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Front-end Developer",
                                                            className="text-sm/6 font-semibold text-indigo-600",
                                                        ),
                                                    ]
                                                ),
                                            ],
                                        )
                                    ]
                                ),
                                html.Li(
                                    children=[
                                        html.Div(
                                            className="flex items-center gap-x-6",
                                            children=[
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1438761681033-6461ffad8d80?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-16 rounded-full outline outline-1 -outline-offset-1 outline-black/5",
                                                ),
                                                html.Div(
                                                    children=[
                                                        html.H3(
                                                            "Courtney Henry",
                                                            className="text-base/7 font-semibold tracking-tight text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Designer",
                                                            className="text-sm/6 font-semibold text-indigo-600",
                                                        ),
                                                    ]
                                                ),
                                            ],
                                        )
                                    ]
                                ),
                                html.Li(
                                    children=[
                                        html.Div(
                                            className="flex items-center gap-x-6",
                                            children=[
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-16 rounded-full outline outline-1 -outline-offset-1 outline-black/5",
                                                ),
                                                html.Div(
                                                    children=[
                                                        html.H3(
                                                            "Tom Cook",
                                                            className="text-base/7 font-semibold tracking-tight text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Director of Product",
                                                            className="text-sm/6 font-semibold text-indigo-600",
                                                        ),
                                                    ]
                                                ),
                                            ],
                                        )
                                    ]
                                ),
                            ],
                        ),
                    ],
                )
            ],
        )
    ]
)


if __name__ == "__main__":
    app.run(debug=True)
