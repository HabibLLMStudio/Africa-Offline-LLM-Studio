from backend.math_engine.math_router import process_math_query


TESTS = [
    {
        "query": "2 + 5",
        "expected": "7",
    },
    {
        "query": "12 - 7",
        "expected": "5",
    },
    {
        "query": "4 * 6",
        "expected": "24",
    },
    {
        "query": "factorize x^2 - 9",
        "expected": "(x - 3)*(x + 3)",
    },
    {
        "query": "factor x^2 + 5x + 6",
        "expected": "(x + 2)*(x + 3)",
    },
    {
        "query": "expand (x + 2)(x + 3)",
        "expected": "x**2 + 5*x + 6",
    },
    {
        "query": "expand (2x + 3)(x - 4)",
        "expected": "2*x**2 - 5*x - 12",
    },
    {
        "query": "simplify 3x + 5x - 2",
        "expected": "8*x - 2",
    },
    {
        "query": "solve 2x + 5 = 15",
        "expected": "x = 5",
    },
    {
        "query": "differentiate x^2 + 3*x",
        "expected": "2*x + 3",
    },
    {
        "query": "integrate x^2",
        "expected": "x**3/3 + C",
    },
    {
        "query": "integrate 2*x",
        "expected": "x**2 + C",
    },
    {
        "query": "integrate x^3 + 2*x",
        "expected": "x**4/4 + x**2 + C",
    },
    {
        "query": "what is the area of a circle with radius 7",
        "expected": "A = 49*pi",
    },
    {
        "query": "find the circumference of a circle with radius 7",
        "expected": "C = 14*pi",
    },
    {
        "query": "find the area of a rectangle with length 10 and width 5",
        "expected": "A = 50",
    },
]


def run_regression_tests():
    total = len(TESTS)
    passed = 0
    failed = 0

    print("=" * 80)
    print("DAY 4 REGRESSION TEST")
    print("=" * 80)

    for number, test in enumerate(TESTS, start=1):
        query = test["query"]
        expected = test["expected"]

        print()
        print(f"TEST {number}/{total}")
        print(f"QUERY    : {query}")
        print(f"EXPECTED : {expected}")

        try:
            result = process_math_query(query)

            status = result.get("status")
            answer = result.get("answer")

            print(f"STATUS   : {status}")
            print(f"ANSWER   : {answer}")

            if status == "success" and answer == expected:
                passed += 1
                print("RESULT   : PASS")
            else:
                failed += 1
                print("RESULT   : FAIL")

        except Exception as exc:
            failed += 1
            print("RESULT   : FAIL")
            print(f"ERROR    : {type(exc).__name__}: {exc}")

    print()
    print("=" * 80)
    print("DAY 4 REGRESSION SUMMARY")
    print("=" * 80)
    print()
    print(f"TOTAL TESTS : {total}")
    print(f"PASSED       : {passed}")
    print(f"FAILED       : {failed}")
    print()

    if failed == 0:
        print("DAY 4 REGRESSION TEST: PASSED")
        print("ALL TESTED MATH ENGINE DOMAINS ARE WORKING")
        print("=" * 80)
        return 0

    print("DAY 4 REGRESSION TEST: FAILED")
    print("SOME MATH ENGINE TESTS REQUIRE ATTENTION")
    print("=" * 80)
    return 1


if __name__ == "__main__":
    raise SystemExit(run_regression_tests())