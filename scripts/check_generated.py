from generate import OUT, generate

if OUT.read_text() != generate():
    raise SystemExit("Generated tools are out of date. Run python scripts/generate.py")
