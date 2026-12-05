#include "summary.hpp"

#include <cmath>
#include <iostream>
#include <string>
#include <vector>

namespace {

int failures = 0;

void check(bool condition, const std::string& description) {
    if (condition) {
        std::cout << "PASS: " << description << '\n';
    } else {
        std::cerr << "FAIL: " << description << '\n';
        ++failures;
    }
}

void test_empty_input() {
    const auto result = metrics::summarise({});
    check(!result.has_value(), "empty input has no summary");
}

void test_single_value() {
    const auto result = metrics::summarise({7});
    check(result.has_value(), "single value returns a summary");
    if (result) {
        check(result->minimum == 7, "single value minimum");
        check(result->maximum == 7, "single value maximum");
        check(std::abs(result->mean - 7.0) < 1e-12,
              "single value mean");
    }
}

void test_mixed_values() {
    const auto result = metrics::summarise({4, -2, 8, 2});
    check(result.has_value(), "mixed values return a summary");
    if (result) {
        check(result->minimum == -2, "mixed values minimum");
        check(result->maximum == 8, "mixed values maximum");
        check(std::abs(result->mean - 3.0) < 1e-12,
              "mixed values mean");
    }
}

void test_repeated_values() {
    const auto result = metrics::summarise({5, 5, 5});
    check(result.has_value(), "repeated values return a summary");
    if (result) {
        check(result->minimum == 5 && result->maximum == 5,
              "repeated values bounds");
        check(std::abs(result->mean - 5.0) < 1e-12,
              "repeated values mean");
    }
}

} // namespace

int main() {
    test_empty_input();
    test_single_value();
    test_mixed_values();
    test_repeated_values();

    if (failures != 0) {
        std::cerr << failures << " test check(s) failed.\n";
        return 1;
    }

    std::cout << "All reference-project checks passed.\n";
    return 0;
}
