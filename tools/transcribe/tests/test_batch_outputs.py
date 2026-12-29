import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import transcribe_diarize as cli


class BatchOutputTests(unittest.TestCase):
    def test_colliding_destinations_fail_before_transcription(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = [root / "room-a" / "interview.wav", root / "room-b" / "interview.wav"]
            for source in sources:
                source.parent.mkdir()
                source.touch()
            output = root / "out"
            for flags in ([], ["--dry-run"]):
                with self.subTest(flags=flags), patch.object(sys, "argv", [
                    "transcribe", *map(str, sources), "--out-dir", str(output), *flags
                ]), patch.object(cli, "_ensure_api_key"), patch.object(cli, "_create_client") as client:
                    errors = io.StringIO()
                    with contextlib.redirect_stderr(errors), self.assertRaises(SystemExit) as error:
                        cli.main()
                    self.assertNotEqual(error.exception.code, 0)
                    self.assertIn("interview.transcript.txt", errors.getvalue())
                    client.assert_not_called()
                    self.assertFalse(output.exists())

    def test_single_input_can_replace_an_explicit_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "input.wav"
            source.touch()
            output = Path(tmp) / "existing.txt"
            output.write_text("old result", encoding="utf-8")
            args = ["transcribe", str(source), "--out", str(output)]
            with patch.object(sys, "argv", args), patch.object(cli, "_ensure_api_key"), \
                    patch.object(cli, "_create_client"), patch.object(cli, "_run_one", return_value="new result"):
                with contextlib.redirect_stdout(io.StringIO()):
                    cli.main()
            self.assertEqual(output.read_text(encoding="utf-8"), "new result")

    def test_distinct_inputs_write_their_own_transcripts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = [root / "first.wav", root / "second.wav"]
            for source in sources:
                source.touch()
            output = root / "out"
            with patch.object(sys, "argv", ["transcribe", *map(str, sources), "--out-dir", str(output)]), \
                    patch.object(cli, "_ensure_api_key"), patch.object(cli, "_create_client"), \
                    patch.object(cli, "_run_one", side_effect=["first result", "second result"]):
                with contextlib.redirect_stdout(io.StringIO()):
                    cli.main()
            for source in sources:
                result = output / f"{source.stem}.transcript.txt"
                self.assertEqual(result.read_text(encoding="utf-8"), f"{source.stem} result")
