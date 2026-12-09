import os

ENTRY = (
    "Zesty base1:patchouli4,white musk3,vanilla2,vetiver1,tonka1,opoponax1;"
    "heart2:Turkish rose5,jasmine4,ylang ylang2,mimosa1;"
    "top3:orange5,mandarin4,bergamot4,orange blossom3;"
    "40drops=2ml+8ml EtOH 20%;macerate 14d dark,shake daily;"
    "patch-test;flammable;ventilate;avoid eyes/broken skin"
)


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
