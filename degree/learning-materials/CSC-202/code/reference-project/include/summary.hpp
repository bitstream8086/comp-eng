#ifndef CSC202_SUMMARY_HPP
#define CSC202_SUMMARY_HPP

#include <optional>
#include <vector>

namespace metrics {

struct Summary {
    int minimum;
    int maximum;
    double mean;
};

// Returns no value for an empty input. Otherwise returns the minimum,
// maximum and arithmetic mean of the supplied integer values.
std::optional<Summary> summarise(const std::vector<int>& values);

} // namespace metrics

#endif // CSC202_SUMMARY_HPP
