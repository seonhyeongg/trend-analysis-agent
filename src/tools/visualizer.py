import matplotlib.pyplot as plt
import pandas as pd
import os
import seaborn as sns
from src.utils import create_dynamic_filename
from src.config import config
from matplotlib import font_manager, rc


def set_korean_font():
    """matplotlib에서 한글을 올바르게 표시하기 위해 시스템에 맞는 폰트를 설정한다."""
    font_found = False

    print("--- 한글 폰트 설정 시도 ---")

    if os.name == "posix":
        font_paths_to_check = [
            "/System/Library/Fonts/Supplemental/AppleGothic.ttf",
            "/System/Library/Fonts/AppleSDGothicNeo.ttc",
            "/Library/Fonts/AppleGothic.ttf",
            "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
        ]
        print(f"macOS/Linux에서 다음 경로의 폰트를 확인합니다: {font_paths_to_check}")

        for font_path in font_paths_to_check:
            if os.path.exists(font_path):
                print(f"'{font_path}'에서 폰트를 찾았습니다.")
                try:
                    font_name = font_manager.FontProperties(fname=font_path).get_name()
                    rc("font", family=font_name)
                    font_found = True
                    print(
                        f"성공: Matplotlib의 기본 폰트를 '{font_name}'(으)로 설정했습니다."
                    )
                    break
                except Exception as e:
                    print(
                        f"오류: '{font_path}' 폰트는 찾았으나 Matplotlib에 설정하는 중 오류 발생: {e}"
                    )

    elif os.name == "nt":
        font_path_win = "c:/Windows/Fonts/malgun.ttf"
        print(f"Windows에서 다음 경로의 폰트를 확인합니다: ['{font_path_win}']")
        if os.path.exists(font_path_win):
            print(f"'{font_path_win}'에서 폰트를 찾았습니다.")
            try:
                font_name = font_manager.FontProperties(fname=font_path_win).get_name()
                rc("font", family=font_name)
                font_found = True
                print(
                    f"성공: Matplotlib의 기본 폰트를 '{font_name}'(으)로 설정했습니다."
                )
            except Exception as e:
                print(
                    f"오류: '{font_path_win}' 폰트는 찾았으나 Matplotlib에 설정하는 중 오류 발생: {e}"
                )

    if not font_found:
        print(
            "경고: 지정된 경로에서 사용 가능한 한글 폰트를 찾지 못했습니다. 차트의 한글이 깨질 수 있습니다."
        )

    plt.rcParams["axes.unicode_minus"] = False
    print("--- 한글 폰트 설정 완료 ---")


def create_image_chart(trend_data: dict, keywords: list) -> str:
    """Google Trends 데이터로 시계열 차트를 생성하고 이미지 파일로 저장한다.

    Args:
        trend_data: 키워드를 키로, Google Trends 데이터 리스트를 값으로 갖는 딕셔너리.
        keywords: 차트에 포함할 키워드 리스트.

    Returns:
        성공적으로 생성된 차트 이미지의 파일명. 데이터가 없거나 오류 발생 시
        빈 문자열을 반환한다.
    """
    try:
        if not trend_data or not any(trend_data.values()):
            return ""

        plt.style.use("seaborn-v0_8-darkgrid")
        set_korean_font()

        all_dfs = []
        for keyword in keywords:
            data = trend_data.get(keyword)
            if data and data != "No data":
                df = pd.DataFrame(data)
                df["date"] = pd.to_datetime(df["date"])
                df.rename(columns={keyword: "value"}, inplace=True)
                df["keyword"] = keyword
                if "isPartial" in df.columns:
                    df = df.drop(columns=["isPartial"])
                all_dfs.append(df)

        if not all_dfs:
            return ""

        merged_df = pd.concat(all_dfs, ignore_index=True)
        merged_df["value"] = merged_df["value"].fillna(0).astype(int)

        fig, ax = plt.subplots(figsize=(16, 9))

        palette = sns.color_palette("Paired", len(keywords))

        for i, keyword in enumerate(keywords):
            keyword_df = merged_df[merged_df["keyword"] == keyword]
            if keyword_df.empty:
                continue

            color = palette[i]

            sns.lineplot(
                data=keyword_df,
                x="date",
                y="value",
                color=color,
                label=keyword,
                ax=ax,
                linewidth=2.5,
            )

            max_point = keyword_df.loc[keyword_df["value"].idxmax()]
            min_point = keyword_df.loc[keyword_df["value"].idxmin()]

            ax.scatter(
                max_point["date"],
                max_point["value"],
                marker="*",
                s=250,
                color=color,
                ec="white",
                lw=1.5,
                zorder=5,
            )
            ax.text(
                max_point["date"],
                max_point["value"],
                f" {max_point['value']}",
                color="white",
                fontsize=12,
                va="center",
                ha="left",
            )

            ax.scatter(
                min_point["date"],
                min_point["value"],
                marker="o",
                s=150,
                color=color,
                ec="white",
                lw=1.5,
                zorder=5,
            )

        ax.set_title(
            "시간에 따른 키워드 트렌드 분석",
            fontsize=24,
            fontweight="bold",
            pad=25,
            color="white",
        )
        ax.set_xlabel("날짜", fontsize=16, labelpad=20, color="white")
        ax.set_ylabel("관심도 지수", fontsize=16, labelpad=20, color="white")

        legend = ax.legend(title="키워드", loc="best", fontsize=12)
        plt.setp(legend.get_title(), color="white", fontweight="bold")
        plt.setp(legend.get_texts(), color="white")

        ax.tick_params(axis="x", rotation=30, colors="white", labelsize=12)
        ax.tick_params(axis="y", colors="white", labelsize=12)

        fig.patch.set_facecolor("#121212")
        ax.set_facecolor("#121212")

        plt.tight_layout()

        filename = create_dynamic_filename("trend_chart", "png", keywords)
        os.makedirs(config.output_dir, exist_ok=True)
        filepath = os.path.join(config.output_dir, filename)

        plt.savefig(
            filepath, dpi=300, bbox_inches="tight", facecolor=fig.get_facecolor()
        )
        plt.close(fig)

        print(f"--- 차트 생성 완료: {filepath} ---")
        return filename

    except Exception as e:
        print(f"차트 생성 중 오류 발생: {e}")
        return ""
