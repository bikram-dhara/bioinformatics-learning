# Quest 1: The Building Blocks

# 1
def read_fasta(filename):
  genes = {}
  try:
    with open(filename) as f:
      for line in f:
        line = line.strip()
        if not line:
          continue
        if line.startswith(">"):
          name = line[1:]
          genes[name] = ""
        else:
          genes[name] += line.upper()
      return genes
  except FileNotFoundError:
    print(f"File not found: {filename}")
    return None

# 2
valid = ["A", "T", "G", "C"]
def is_valid(seq):
  if not seq:
    return False
  for s in seq:
    if s not in valid:
      return False
  return True

# 3
def gc_percent(seq):
  if not is_valid(seq):
    return None
  return (seq.count("G") + seq.count("C")) / len(seq) * 100

# 4
def has_start(seq):
  if not is_valid(seq):
    return False
  return seq.startswith("ATG")

# 5
def has_stop(seq):
  if not is_valid(seq):
    return False
  if len(seq) % 3 != 0:
    return False
  return seq[-3:] in ["TAA", "TAG", "TGA"]

assert has_stop("ATGTAA") is True
assert has_stop("ATGTAAG") is False      # out of frame
assert has_stop("ATGCCCGGG") is False
assert is_valid("ATGC") and not is_valid("ATGN") and not is_valid("")

# Quest 2: One Summary per Gene
def summarize(seq):
  return {
    "length": len(seq),
    "valid": is_valid(seq),
    "gc": gc_percent(seq),
    "start": has_start(seq),
    "stop": has_stop(seq)
  }

s = summarize("ATGTAA")
assert s["length"] == 6 and round(s["gc"], 1) == 16.7 and s["stop"] is True
s = summarize("ATGNNNTAA")
assert s["valid"] is False and s["gc"] is None

# Quest 3: The Report

# ---- Stage 1: Summarize every gene ----
def summarize_all(genes):
    reports = {}
    for name, seq in genes.items():
        reports[name] = summarize(seq)
    return reports

# ---- Stage 2: Print table and calculate totals ----
def print_report(reports):
    print(f"{'Gene':<14}{'Length':<8}{'GC%':<7}{'Start':<7}{'Stop'}")
    total_genes = len(reports)
    valid_count = 0
    total_bases = 0
    gc_values = []
    longest_name = None
    longest_length = 0

    for name, info in reports.items():
        total_bases += info["length"]
        if info["valid"]:
            valid_count += 1
            gc_values.append(info["gc"])

            if info["length"] > longest_length:
                longest_length = info["length"]
                longest_name = name

            start = "yes" if info["start"] else "no"
            stop = "yes" if info["stop"] else "no"

            print(
                f"{name:<14}"
                f"{info['length']:<8}"
                f"{info['gc']:<7.1f}"
                f"{start:<7}"
                f"{stop}"
            )

        else:
            print(f"{name:<14}{info['length']:<8}Invalid")

    # Calculate mean GC percentage using valid genes only
    if gc_values:
        mean_gc = sum(gc_values) / len(gc_values)
        mean_text = f"{mean_gc:.1f}%"
    else:
        mean_text = "N/A"

    # Print totals
    if longest_name is not None:
        longest_text = f"{longest_name} ({longest_length})"
    else:
        longest_text = "None"

    print(
        f"Totals: {total_genes} genes | "
        f"{valid_count} valid | "
        f"{total_bases} bases | "
        f"mean GC {mean_text} | "
        f"longest valid: {longest_text}"
    )


# ---- Stage 3: Main program ----
def main(filename="genes3.fasta"):
    genes = read_fasta(filename)
    if genes is None:
        return
    reports = summarize_all(genes)
    print_report(reports)


# Run the program
main()

# To demonstrate the missing-file message, replace the line above with:
# main("nope.fasta")
