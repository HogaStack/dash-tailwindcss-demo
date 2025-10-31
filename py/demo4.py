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


app = Dash(__name__, title="Dash TailwindCSS Plugin Demo4")


app.layout = html.Div(
    [
        html.Div(
            className="relative overflow-hidden bg-white",
            children=[
                html.Div(
                    className="pb-80 pt-16 sm:pb-40 sm:pt-24 lg:pb-48 lg:pt-40",
                    children=[
                        html.Div(
                            className="relative mx-auto max-w-7xl px-4 sm:static sm:px-6 lg:px-8",
                            children=[
                                html.Div(
                                    className="sm:max-w-lg",
                                    children=[
                                        html.H1(
                                            "Summer styles are finally here",
                                            className="text-4xl font-bold tracking-tight text-gray-900 sm:text-6xl",
                                        ),
                                        html.P(
                                            "This year, our new summer collection will shelter you from the harsh elements of a world that doesn't care if you live or die.",
                                            className="mt-4 text-xl text-gray-500",
                                        ),
                                    ],
                                ),
                                html.Div(
                                    children=[
                                        html.Div(
                                            className="mt-10",
                                            children=[
                                                html.Div(
                                                    **{"aria-hidden": "true"},
                                                    className="pointer-events-none lg:absolute lg:inset-y-0 lg:mx-auto lg:w-full lg:max-w-7xl",
                                                    children=[
                                                        html.Div(
                                                            className="absolute transform sm:left-1/2 sm:top-0 sm:translate-x-8 lg:left-1/2 lg:top-1/2 lg:-translate-y-1/2 lg:translate-x-8",
                                                            children=[
                                                                html.Div(
                                                                    className="flex items-center space-x-6 lg:space-x-8",
                                                                    children=[
                                                                        html.Div(
                                                                            className="grid shrink-0 grid-cols-1 gap-y-6 lg:gap-y-8",
                                                                            children=[
                                                                                html.Div(
                                                                                    className="h-64 w-44 overflow-hidden rounded-lg sm:opacity-0 lg:opacity-100",
                                                                                    children=[
                                                                                        html.Img(
                                                                                            src="https://tailwindcss.com/plus-assets/img/ecommerce-images/home-page-03-hero-image-tile-01.jpg",
                                                                                            alt="",
                                                                                            className="size-full object-cover",
                                                                                        )
                                                                                    ],
                                                                                ),
                                                                                html.Div(
                                                                                    className="h-64 w-44 overflow-hidden rounded-lg",
                                                                                    children=[
                                                                                        html.Img(
                                                                                            src="https://tailwindcss.com/plus-assets/img/ecommerce-images/home-page-03-hero-image-tile-02.jpg",
                                                                                            alt="",
                                                                                            className="size-full object-cover",
                                                                                        )
                                                                                    ],
                                                                                ),
                                                                            ],
                                                                        ),
                                                                        html.Div(
                                                                            className="grid shrink-0 grid-cols-1 gap-y-6 lg:gap-y-8",
                                                                            children=[
                                                                                html.Div(
                                                                                    className="h-64 w-44 overflow-hidden rounded-lg",
                                                                                    children=[
                                                                                        html.Img(
                                                                                            src="https://tailwindcss.com/plus-assets/img/ecommerce-images/home-page-03-hero-image-tile-03.jpg",
                                                                                            alt="",
                                                                                            className="size-full object-cover",
                                                                                        )
                                                                                    ],
                                                                                ),
                                                                                html.Div(
                                                                                    className="h-64 w-44 overflow-hidden rounded-lg",
                                                                                    children=[
                                                                                        html.Img(
                                                                                            src="https://tailwindcss.com/plus-assets/img/ecommerce-images/home-page-03-hero-image-tile-04.jpg",
                                                                                            alt="",
                                                                                            className="size-full object-cover",
                                                                                        )
                                                                                    ],
                                                                                ),
                                                                                html.Div(
                                                                                    className="h-64 w-44 overflow-hidden rounded-lg",
                                                                                    children=[
                                                                                        html.Img(
                                                                                            src="https://tailwindcss.com/plus-assets/img/ecommerce-images/home-page-03-hero-image-tile-05.jpg",
                                                                                            alt="",
                                                                                            className="size-full object-cover",
                                                                                        )
                                                                                    ],
                                                                                ),
                                                                            ],
                                                                        ),
                                                                        html.Div(
                                                                            className="grid shrink-0 grid-cols-1 gap-y-6 lg:gap-y-8",
                                                                            children=[
                                                                                html.Div(
                                                                                    className="h-64 w-44 overflow-hidden rounded-lg",
                                                                                    children=[
                                                                                        html.Img(
                                                                                            src="https://tailwindcss.com/plus-assets/img/ecommerce-images/home-page-03-hero-image-tile-06.jpg",
                                                                                            alt="",
                                                                                            className="size-full object-cover",
                                                                                        )
                                                                                    ],
                                                                                ),
                                                                                html.Div(
                                                                                    className="h-64 w-44 overflow-hidden rounded-lg",
                                                                                    children=[
                                                                                        html.Img(
                                                                                            src="https://tailwindcss.com/plus-assets/img/ecommerce-images/home-page-03-hero-image-tile-07.jpg",
                                                                                            alt="",
                                                                                            className="size-full object-cover",
                                                                                        )
                                                                                    ],
                                                                                ),
                                                                            ],
                                                                        ),
                                                                    ],
                                                                )
                                                            ],
                                                        )
                                                    ],
                                                ),
                                                html.A(
                                                    "Shop Collection",
                                                    href="#",
                                                    className="inline-block rounded-md border border-transparent bg-indigo-600 px-8 py-3 text-center font-medium text-white hover:bg-indigo-700",
                                                ),
                                            ],
                                        )
                                    ]
                                ),
                            ],
                        )
                    ],
                )
            ],
        )
    ]
)


if __name__ == "__main__":
    app.run(debug=True)
