"""Runs every practice program in practice/cluster for real and saves what they print to cluster_outputs.json.
Needs: Java 17+/21, and  pip install pyspark   (its jars include Scala and GraphX).     Run:  python run_cluster_tests.py"""
import json, os, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRAC = ROOT / "practice" / "cluster"
import pyspark
SPARK_HOME = pathlib.Path(pyspark.__file__).parent
JAVA_HOME = os.environ.get("JAVA_HOME") or next(str(p) for p in pathlib.Path("C:/Program Files/Java").glob("jdk-*"))
ENV = dict(os.environ, JAVA_HOME=JAVA_HOME, SPARK_HOME=str(SPARK_HOME), PYSPARK_PYTHON=sys.executable, PYTHONIOENCODING="utf-8", SPARK_LOCAL_IP="127.0.0.1")
ENV["PATH"] = JAVA_HOME + "\\bin;" + ENV["PATH"]
JAVA = str(pathlib.Path(JAVA_HOME) / "bin" / "java.exe")
OUT = {}


def clean(text):
    text = re.sub(r"at [A-Za-z]:\\[^ ]*?\.scala:(\d+)", r"at <console>:\1", text)
    text = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", text)
    text = "\n".join(l for l in text.splitlines() if not re.match(r"^(SUCCESS|ERROR):", l) and not re.search(r"__/__|_\\ \\/|/___/|version \d|^scala>\s*$", l))
    drop = ("WARNING:", "Setting default log level", "To adjust logging", "Using Spark's default log4j", "Welcome to", "Using Scala", "Type in expressions", "Type :help", "Spark context", "Spark session", "Warning:", "NativeCodeLoader", "SLF4J", "log4j", "Picked up", "Loading ", "Loaded", "scala> :quit", "Exiting")
    lines = [l for l in text.splitlines() if l.strip() and not any(d in l for d in drop) and not l.startswith("      ") or l.startswith("      ") and "__" not in l and "/_/" not in l and "_\\" not in l]
    return "\n".join(l.rstrip() for l in lines).strip()


def run_scala_plain(name, stdin=""):
    script = PRAC / "scala" / f"{name}.scala"
    cp = str(SPARK_HOME / "jars" / "*")
    r = subprocess.run([JAVA, "-cp", cp, "scala.tools.nsc.MainGenericRunner", "-usejavacp", str(script)], input=stdin, capture_output=True, text=True, cwd=PRAC, env=ENV, timeout=300)
    OUT[name] = clean(r.stdout + (("\nERR: " + r.stderr[-600:]) if r.returncode else ""))
    print(name, "OK" if r.returncode == 0 else "FAILED", "|", OUT[name][:70].replace("\n", " / "))


def run_spark_shell(name):
    script = PRAC / "spark_scala" / f"{name}.scala"
    cmd = [str(SPARK_HOME / "bin" / "spark-shell.cmd"), "--master", "local[2]", "--conf", "spark.ui.enabled=false", "-i", str(script)]
    r = subprocess.run(cmd, input=":quit\n", capture_output=True, text=True, cwd=PRAC, env=ENV, timeout=600)
    text = r.stdout
    OUT[name] = clean(text)
    print(name, "rc", r.returncode, "|", OUT[name][:70].replace("\n", " / "))
    if r.returncode or "error:" in text:
        print("---- stderr/stdout tail ----\n", (r.stderr + text)[-1500:])


def run_pyspark(name):
    script = PRAC / "pyspark" / f"{name}.py"
    r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, cwd=PRAC, env=ENV, timeout=600)
    OUT[name] = clean(r.stdout)
    print(name, "rc", r.returncode, "|", OUT[name][:70].replace("\n", " / "))
    if r.returncode:
        print("---- stderr tail ----\n", r.stderr[-1500:])


if __name__ == "__main__":
    which = sys.argv[1:] or ["plain", "shell", "py"]
    if "plain" in which:
        run_scala_plain("student_result", "Aman\n80\n90\n85\n")
        run_scala_plain("billing", "500\n5\n")
        for n in ["array_analysis", "product_ids", "marks_analysis", "factorial", "map_students", "map_filter_foldleft", "mutable_vs_immutable", "lazylist"]:
            run_scala_plain(n)
    if "shell" in which:
        for n in ["rdd_basics", "rdd_programs", "rdd_shared", "graphx", "graphx_algorithms", "sparksql"]:
            run_spark_shell(n)
    if "py" in which:
        for n in ["sql_demo", "ml_regression", "ml_classification", "ml_kmeans", "ml_heatmap", "ml_features"]:   # streaming_demo needs winutils on Windows, so it is not run here
            run_pyspark(n)
    path = pathlib.Path(__file__).parent / "cluster_outputs.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    old.update(OUT)
    path.write_text(json.dumps(old, indent=1), encoding="utf-8")
    print("saved", len(old), "outputs")
