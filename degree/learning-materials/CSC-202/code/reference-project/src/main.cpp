#include "summary.hpp"

#include <charconv>
#include <iostream>
#include <string_view>
#include <system_error>
#include <vector>

int main(int argc, char* argv[]) {
    if (argc < 2) {
        std::cerr << "Usage: summary_cli INTEGER [INTEGER ...]\n";
        return 2;
    }

    std::vector<int> values;
    values.reserve(static_cast<std::size_t>(argc - 1));

    for (int index = 1; index < argc; ++index) {
        const std::string_view token(argv[index]);
        int value = 0;
        const auto result = std::from_chars(
            token.data(), token.data() + token.size(), value
        );

        if (result.ec != std::errc{} ||
            result.ptr != token.data() + token.size()) {
            std::cerr << "Invalid integer argument: " << token << '\n';
            return 2;
        }

        values.push_back(value);
    }

    const auto result = metrics::summarise(values);
    if (!result) {
        std::cerr << "No values were supplied.\n";
        return 2;
    }

    std::cout << "minimum: " << result->minimum << '\n'
              << "maximum: " << result->maximum << '\n'
              << "mean: " << result->mean << '\n';
    return 0;
}
