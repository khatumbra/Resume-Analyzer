from ui.gradio_ui import create_ui


def main():

    print("=" * 60)
    print("          RESUME ANALYZER")
    print("=" * 60)

    print("\nStarting Gradio UI...")

    demo = create_ui()

    demo.launch()


if __name__ == "__main__":
    main()