from game_engine import GameEngine, GameGuessComponents


class TestClient:
    """This is a client only used for testing the game engine. It was generated entirely by AI. It will not be used in the project."""

    def __init__(self, game_engine: GameEngine | None = None):
        self.game = game_engine if game_engine is not None else GameEngine()

    @staticmethod
    def _label(item) -> str:
        if item is None:
            return "None"
        if hasattr(item, "name"):
            return str(item.name)
        return str(item)

    def _choose_from_list(self, title: str, options: list, allow_zero_for_none: bool = False):
        print(f"\n--- {title} ---")
        start_idx = 0 if allow_zero_for_none else 1
        for i, opt in enumerate(options, start=start_idx):
            print(f"[{i}] {self._label(opt)}")

        min_val = 0 if allow_zero_for_none else 1
        max_val = len(options) - 1 if allow_zero_for_none else len(options)

        while True:
            choice = self.prompt_num_input("Enter choice:")
            if min_val <= choice <= max_val:
                if allow_zero_for_none and choice == 0:
                    return None
                return options[choice] if allow_zero_for_none else options[choice - 1]
            print(f"Please choose a number between {min_val} and {max_val}.")

    def _choose_pass_filter(self, current_cutoff: int | None):
        options = self.game.get_pass_filter_options()
        selected = self._choose_from_list("Choose Pass Filter", options)
        if selected is None:
            return None, None

        low_hz, high_hz = self.game.RAND_CUTOFF_FREQ_RANGE
        step_hz = self.game.CUTOFF_FREQ_STEP
        default_hz = current_cutoff if current_cutoff is not None else 1100

        while True:
            raw = input(f"Enter cutoff frequency in Hz ({low_hz}-{high_hz}, step {step_hz}) [Enter for {default_hz}]: ").strip()
            if raw == "":
                return selected, default_hz
            try:
                freq = int(raw)
            except ValueError:
                print("Answer must be a whole number")
                continue
            if low_hz <= freq <= high_hz:
                return selected, freq
            print(f"Frequency must be between {low_hz} and {high_hz}.")

    def _print_guess(self, guess: GameGuessComponents):
        pf_text = self._label(guess.pass_filter_type)
        if guess.pass_filter_type is not None:
            pf_text = f"{pf_text} @ {guess.cutoff_frequency} Hz"

        print("\nCurrent Guess:")
        print(f"  Original Sound : {self._label(guess.original_sound_path)}")
        print(f"  Pass Filter    : {pf_text}")
        print(f"  Convolution    : {self._label(guess.convolution_sound_path)}")

    def _print_result(self, result: dict):
        checks = result.get("checks", {})
        freq_labels = {
            "WITHIN_HALF_TO_DOUBLE": "CORRECT (within 0.5x-2x of target)",
            "TOO_LOW": "WRONG (below 0.5x of target)",
            "TOO_HIGH": "WRONG (above 2x of target)",
            "NO_FILTER_NEEDED": "CORRECT (no filter used)",
            "NO_FILTER_ON_TARGET": "WRONG (target had no pass filter)",
            "MISSING_CUTOFF": "WRONG (no cutoff frequency set)",
        }
        freq_text = freq_labels.get(
            checks.get("freq_feedback", ""),
            "CORRECT" if checks.get("cutoff_frequency") else "WRONG",
        )

        print("\n--- Guess Results ---")
        print(f"  Original Sound : {'CORRECT' if checks.get('original_sound_path') else 'WRONG'}")
        print(f"  Pass Filter    : {'CORRECT' if checks.get('pass_filter_type') else 'WRONG'}")
        print(f"  Cutoff Freq    : {freq_text}")
        print(f"  Convolution    : {'CORRECT' if checks.get('convolution_sound_path') else 'WRONG'}")
        print(f"  Attempts Left  : {result.get('attempts_left', 'N/A')}")

    def _print_answer_and_replay(self, won: bool, answer: GameGuessComponents):
        print("\n" + "=" * 30)
        print("YOU WIN!" if won else "YOU LOSE!")
        print("=" * 30)
        print("Correct Answer:")
        print(f"  Original Sound : {self._label(answer.original_sound_path)}")
        if answer.pass_filter_type is None:
            print("  Pass Filter    : None")
        else:
            print(f"  Pass Filter    : {self._label(answer.pass_filter_type)} @ {answer.cutoff_frequency} Hz")
        print(f"  Convolution    : {self._label(answer.convolution_sound_path)}")

        print("\nReplaying target audio...")
        self.game.play_target_audio()

    def run_game(self):
        game = self.game

        while True:
            game.start_game()
            print("\n" + "=" * 30)
            print("AUDIOFILTLE TEST CLIENT")
            print("=" * 30)
            print("Playing target audio...")
            game.play_target_audio()

            guess = GameGuessComponents()

            while game.is_running:
                print(f"\nAttempts remaining: {game.attempts_left}")
                self._print_guess(guess)

                print("\nActions:")
                print("  [1] Select original sound")
                print("  [2] Select pass filter & cutoff frequency")
                print("  [3] Select convolution sound")
                print("  [4] Replay target audio")
                print("  [5] Listen to your audio so far")
                print("  [6] Submit guess")

                action = self.prompt_num_input("Choose an action:")

                if action == 1:
                    sound_opts = game.get_original_sound_options()
                    guess.original_sound_path = self._choose_from_list("Choose Original Sound", sound_opts)
                elif action == 2:
                    pf_type, freq = self._choose_pass_filter(guess.cutoff_frequency)
                    guess.pass_filter_type = pf_type
                    guess.cutoff_frequency = freq
                elif action == 3:
                    conv_opts = game.get_convolution_options()
                    guess.convolution_sound_path = self._choose_from_list("Choose Convolution Sound", conv_opts)
                elif action == 4:
                    print("Replaying target audio...")
                    game.play_target_audio()
                elif action == 5:
                    if guess.original_sound_path is None:
                        print("Select an original sound first before previewing.")
                        continue
                    try:
                        preview = game.build_audio_sample(guess)
                        print("Playing your audio so far...")
                        game.play_audio_sample(preview)
                    except Exception as exc:
                        print(f"Could not play preview: {exc}")
                elif action == 6:
                    if guess.original_sound_path is None:
                        print("Select an original sound first before submitting.")
                        continue
                    if not self.prompt_confirm("Submit this guess?"):
                        print("Cancelled.")
                        continue

                    result = game.submit_guess(guess)
                    if game.is_running:
                        self._print_result(result)
                    else:
                        self._print_answer_and_replay(result["won"], result["target"])
                else:
                    print("Invalid action. Pick 1-6.")

            if not self.prompt_confirm("Play again?"):
                print("Goodbye!")
                return

    @staticmethod
    def prompt_confirm(prompt: str):
        while True:
            choice = input(prompt + " (Y/N) ").strip().upper()
            if len(choice) < 1 or choice[0] == 'N':
                return False
            elif choice[0] == 'Y':
                return True

            print("You must answer with Y or N\n")

    @staticmethod
    def prompt_num_input(prompt: str):
        while True:
            answer = input(prompt + " ")
            try:
                return int(answer)
            except ValueError:
                print("Answer must be a whole number")