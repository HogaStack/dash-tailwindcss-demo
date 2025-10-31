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


app = Dash(__name__, title="Dash TailwindCSS Plugin Demo2")


app.layout = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.Div(
                            [
                                html.H2(
                                    "From the blog",
                                    className="text-pretty text-4xl font-semibold tracking-tight text-gray-900 sm:text-5xl",
                                ),
                                html.P(
                                    "Learn how to grow your business with our expert advice.",
                                    className="mt-2 text-lg/8 text-gray-600",
                                ),
                            ],
                            className="mx-auto max-w-2xl lg:mx-0",
                        ),
                        html.Div(
                            [
                                # Article 1
                                html.Article(
                                    [
                                        html.Div(
                                            [
                                                html.Time( 
                                                    "Mar 16, 2020",
                                                    dateTime="2020-03-16",
                                                    className="text-gray-500",
                                                ),
                                                html.A(
                                                    "Marketing",
                                                    href="#",
                                                    className="relative z-10 rounded-full bg-gray-50 px-3 py-1.5 font-medium text-gray-600 hover:bg-gray-100",
                                                ),
                                            ],
                                            className="flex items-center gap-x-4 text-xs",
                                        ),
                                        html.Div(
                                            [
                                                html.H3(
                                                    [
                                                        html.A(
                                                            [
                                                                html.Span(
                                                                    className="absolute inset-0"
                                                                ),
                                                                "Boost your conversion rate",
                                                            ],
                                                            href="#",
                                                        )
                                                    ],
                                                    className="mt-3 text-lg/6 font-semibold text-gray-900 group-hover:text-gray-600",
                                                ),
                                                html.P(
                                                    "Illo sint voluptas. Error voluptates culpa eligendi. Hic vel totam vitae illo. Non aliquid explicabo necessitatibus unde. Sed exercitationem placeat consectetur nulla deserunt vel. Iusto corrupti dicta.",
                                                    className="mt-5 line-clamp-3 text-sm/6 text-gray-600",
                                                ),
                                            ],
                                            className="group relative grow",
                                        ),
                                        html.Div(
                                            [
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1519244703995-f4e0f30006d5?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-10 rounded-full bg-gray-50",
                                                ),
                                                html.Div(
                                                    [
                                                        html.P(
                                                            [
                                                                html.A(
                                                                    [
                                                                        html.Span(
                                                                            className="absolute inset-0"
                                                                        ),
                                                                        "Michael Foster",
                                                                    ],
                                                                    href="#",
                                                                )
                                                            ],
                                                            className="font-semibold text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Co-Founder / CTO",
                                                            className="text-gray-600",
                                                        ),
                                                    ],
                                                    className="text-sm/6",
                                                ),
                                            ],
                                            className="relative mt-8 flex items-center gap-x-4 justify-self-end",
                                        ),
                                    ],
                                    className="flex max-w-xl flex-col items-start justify-between",
                                ),
                                # Article 2
                                html.Article(
                                    [
                                        html.Div(
                                            [
                                                html.Time(
                                                    "Mar 10, 2020",
                                                    dateTime="2020-03-10",
                                                    className="text-gray-500",
                                                ),
                                                html.A(
                                                    "Sales",
                                                    href="#",
                                                    className="relative z-10 rounded-full bg-gray-50 px-3 py-1.5 font-medium text-gray-600 hover:bg-gray-100",
                                                ),
                                            ],
                                            className="flex items-center gap-x-4 text-xs",
                                        ),
                                        html.Div(
                                            [
                                                html.H3(
                                                    [
                                                        html.A(
                                                            [
                                                                html.Span(
                                                                    className="absolute inset-0"
                                                                ),
                                                                "How to use search engine optimization to drive sales",
                                                            ],
                                                            href="#",
                                                        )
                                                    ],
                                                    className="mt-3 text-lg/6 font-semibold text-gray-900 group-hover:text-gray-600",
                                                ),
                                                html.P(
                                                    "Optio cum necessitatibus dolor voluptatum provident commodi et. Qui aperiam fugiat nemo cumque.",
                                                    className="mt-5 line-clamp-3 text-sm/6 text-gray-600",
                                                ),
                                            ],
                                            className="group relative grow",
                                        ),
                                        html.Div(
                                            [
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1517841905240-472988babdf9?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-10 rounded-full bg-gray-50",
                                                ),
                                                html.Div(
                                                    [
                                                        html.P(
                                                            [
                                                                html.A(
                                                                    [
                                                                        html.Span(
                                                                            className="absolute inset-0"
                                                                        ),
                                                                        "Lindsay Walton",
                                                                    ],
                                                                    href="#",
                                                                )
                                                            ],
                                                            className="font-semibold text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Front-end Developer",
                                                            className="text-gray-600",
                                                        ),
                                                    ],
                                                    className="text-sm/6",
                                                ),
                                            ],
                                            className="relative mt-8 flex items-center gap-x-4 justify-self-end",
                                        ),
                                    ],
                                    className="flex max-w-xl flex-col items-start justify-between",
                                ),
                                # Article 3
                                html.Article(
                                    [
                                        html.Div(
                                            [
                                                html.Time(
                                                    "Feb 12, 2020",
                                                    dateTime="2020-02-12",
                                                    className="text-gray-500",
                                                ),
                                                html.A(
                                                    "Business",
                                                    href="#",
                                                    className="relative z-10 rounded-full bg-gray-50 px-3 py-1.5 font-medium text-gray-600 hover:bg-gray-100",
                                                ),
                                            ],
                                            className="flex items-center gap-x-4 text-xs",
                                        ),
                                        html.Div(
                                            [
                                                html.H3(
                                                    [
                                                        html.A(
                                                            [
                                                                html.Span(
                                                                    className="absolute inset-0"
                                                                ),
                                                                "Improve your customer experience",
                                                            ],
                                                            href="#",
                                                        )
                                                    ],
                                                    className="mt-3 text-lg/6 font-semibold text-gray-900 group-hover:text-gray-600",
                                                ),
                                                html.P(
                                                    "Cupiditate maiores ullam eveniet adipisci in doloribus nulla minus. Voluptas iusto libero adipisci rem et corporis. Nostrud sint anim sunt aliqua. Nulla eu labore irure incididunt velit cillum quis magna dolore.",
                                                    className="mt-5 line-clamp-3 text-sm/6 text-gray-600",
                                                ),
                                            ],
                                            className="group relative grow",
                                        ),
                                        html.Div(
                                            [
                                                html.Img(
                                                    src="https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80",
                                                    alt="",
                                                    className="size-10 rounded-full bg-gray-50",
                                                ),
                                                html.Div(
                                                    [
                                                        html.P(
                                                            [
                                                                html.A(
                                                                    [
                                                                        html.Span(
                                                                            className="absolute inset-0"
                                                                        ),
                                                                        "Tom Cook",
                                                                    ],
                                                                    href="#",
                                                                )
                                                            ],
                                                            className="font-semibold text-gray-900",
                                                        ),
                                                        html.P(
                                                            "Director of Product",
                                                            className="text-gray-600",
                                                        ),
                                                    ],
                                                    className="text-sm/6",
                                                ),
                                            ],
                                            className="relative mt-8 flex items-center gap-x-4 justify-self-end",
                                        ),
                                    ],
                                    className="flex max-w-xl flex-col items-start justify-between",
                                ),
                            ],
                            className="mx-auto mt-10 grid max-w-2xl grid-cols-1 gap-x-8 gap-y-16 border-t border-gray-200 pt-10 sm:mt-16 sm:pt-16 lg:mx-0 lg:max-w-none lg:grid-cols-3",
                        ),
                    ],
                    className="mx-auto max-w-7xl px-6 lg:px-8",
                )
            ],
            className="bg-white py-24 sm:py-32",
        )
    ]
)


if __name__ == "__main__":
    app.run(debug=True)
