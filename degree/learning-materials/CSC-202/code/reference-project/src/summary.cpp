#include "summary.hpp"

#include <algorithm>

namespace metrics {

std::optional<Summary> summarise(const std::vector<int>& values) {
    if (values.empty()) {
        return std::nullopt;
    }

    const auto [minimum, maximum] =
        std::minmax_element(values.begin(), values.end());

    long double total = 0.0L;
    for (const int value : values) {
        total += static_cast<long double>(value);
    }

    const long double mean =
        total / static_cast<long double>(values.size());

    return Summary{
        *minimum,
        *maximum,
        static_cast<double>(mean)
    };
}

} // namespace metrics
