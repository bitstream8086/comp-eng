// CSC-201 LAB-02 — Algorithm design, correctness and complexity
// Build: g++ -std=c++17 -Wall -Wextra -Wpedantic -O0 -g algorithms.cpp -o algorithms
// Test:  ./algorithms --self-test
// The examples are bounded teaching implementations, not a production library.

#include <algorithm>
#include <cassert>
#include <cstddef>
#include <functional>
#include <iostream>
#include <limits>
#include <optional>
#include <queue>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

struct SearchResult {
    std::optional<std::size_t> index;
    std::size_t comparisons = 0;
};

SearchResult linear_search(const std::vector<int>& values, int target) {
    SearchResult result;
    for (std::size_t i = 0; i < values.size(); ++i) {
        ++result.comparisons;
        if (values[i] == target) {
            result.index = i;
            return result;
        }
    }
    return result;
}

// Requires a sequence sorted in non-decreasing order.
SearchResult binary_search_trace(const std::vector<int>& values, int target) {
    SearchResult result;
    std::size_t first = 0;
    std::size_t last = values.size(); // Half-open interval [first, last).

    while (first < last) {
        const std::size_t middle = first + (last - first) / 2;
        ++result.comparisons;
        if (values[middle] == target) {
            result.index = middle;
            return result;
        }
        if (values[middle] < target) {
            first = middle + 1;
        } else {
            last = middle;
        }
    }
    return result;
}

struct SortStats {
    std::size_t comparisons = 0;
    std::size_t writes = 0;
};

SortStats insertion_sort(std::vector<int>& values) {
    SortStats stats;
    for (std::size_t i = 1; i < values.size(); ++i) {
        const int current = values[i];
        std::size_t j = i;
        while (j > 0) {
            ++stats.comparisons;
            if (values[j - 1] <= current) break;
            values[j] = values[j - 1];
            ++stats.writes;
            --j;
        }
        values[j] = current;
        ++stats.writes;
    }
    return stats;
}

static void merge_range(std::vector<int>& values, std::vector<int>& buffer,
                        std::size_t first, std::size_t middle, std::size_t last,
                        SortStats& stats) {
    std::size_t left = first;
    std::size_t right = middle;
    std::size_t out = first;

    while (left < middle && right < last) {
        ++stats.comparisons;
        if (values[left] <= values[right]) {
            buffer[out++] = values[left++]; // <= keeps equal-key order stable.
        } else {
            buffer[out++] = values[right++];
        }
        ++stats.writes;
    }
    while (left < middle) {
        buffer[out++] = values[left++];
        ++stats.writes;
    }
    while (right < last) {
        buffer[out++] = values[right++];
        ++stats.writes;
    }
    for (std::size_t i = first; i < last; ++i) {
        values[i] = buffer[i];
        ++stats.writes;
    }
}

static void merge_sort_range(std::vector<int>& values, std::vector<int>& buffer,
                             std::size_t first, std::size_t last, SortStats& stats) {
    if (last - first <= 1) return;
    const std::size_t middle = first + (last - first) / 2;
    merge_sort_range(values, buffer, first, middle, stats);
    merge_sort_range(values, buffer, middle, last, stats);
    merge_range(values, buffer, first, middle, last, stats);
}

SortStats merge_sort(std::vector<int>& values) {
    SortStats stats;
    std::vector<int> buffer(values.size());
    merge_sort_range(values, buffer, 0, values.size(), stats);
    return stats;
}

struct Activity {
    int start;
    int finish;
};

std::vector<Activity> select_activities(std::vector<Activity> activities) {
    for (const auto& activity : activities) {
        if (activity.finish < activity.start) {
            throw std::invalid_argument("Activity finish must not precede start.");
        }
    }
    std::sort(activities.begin(), activities.end(),
              [](const Activity& a, const Activity& b) {
                  if (a.finish != b.finish) return a.finish < b.finish;
                  return a.start < b.start;
              });

    std::vector<Activity> chosen;
    std::optional<int> last_finish;
    for (const auto& activity : activities) {
        if (!last_finish || activity.start >= *last_finish) {
            chosen.push_back(activity);
            last_finish = activity.finish;
        }
    }
    return chosen;
}

// Returns the maximum value for the 0/1 problem: each item is usable at most once.
long long knapsack_01(const std::vector<int>& weights,
                      const std::vector<int>& values, std::size_t capacity) {
    if (weights.size() != values.size()) {
        throw std::invalid_argument("Weights and values must have equal lengths.");
    }
    for (int weight : weights) {
        if (weight < 0) throw std::invalid_argument("Weights must be non-negative.");
    }

    std::vector<long long> previous(capacity + 1, 0);
    std::vector<long long> current(capacity + 1, 0);
    for (std::size_t i = 0; i < weights.size(); ++i) {
        for (std::size_t room = 0; room <= capacity; ++room) {
            current[room] = previous[room];
            const std::size_t weight = static_cast<std::size_t>(weights[i]);
            if (weight <= room) {
                current[room] = std::max(
                    current[room],
                    previous[room - weight] + static_cast<long long>(values[i])
                );
            }
        }
        previous.swap(current);
    }
    return previous[capacity];
}

struct WeightedEdge {
    int from;
    int to;
    int weight;
};

class WeightedGraph {
    std::vector<std::vector<std::pair<int, int>>> adjacency_;
    std::vector<WeightedEdge> edges_;

    void check_vertex(int vertex) const {
        if (vertex < 0 || static_cast<std::size_t>(vertex) >= adjacency_.size()) {
            throw std::out_of_range("Vertex index is outside the graph.");
        }
    }

public:
    explicit WeightedGraph(std::size_t vertex_count) : adjacency_(vertex_count) {}

    std::size_t size() const noexcept { return adjacency_.size(); }

    void add_undirected_edge(int from, int to, int weight) {
        check_vertex(from);
        check_vertex(to);
        if (weight < 0) {
            throw std::invalid_argument("This graph example requires non-negative weights.");
        }
        adjacency_[static_cast<std::size_t>(from)].push_back({to, weight});
        adjacency_[static_cast<std::size_t>(to)].push_back({from, weight});
        edges_.push_back({from, to, weight});
    }

    const std::vector<std::pair<int, int>>& neighbours(int vertex) const {
        check_vertex(vertex);
        return adjacency_[static_cast<std::size_t>(vertex)];
    }

    const std::vector<WeightedEdge>& edges() const noexcept { return edges_; }
};

std::vector<int> breadth_first_search(const WeightedGraph& graph, int start) {
    if (start < 0 || static_cast<std::size_t>(start) >= graph.size()) {
        throw std::out_of_range("Start vertex is outside the graph.");
    }
    std::vector<bool> visited(graph.size(), false);
    std::queue<int> pending;
    std::vector<int> order;
    visited[static_cast<std::size_t>(start)] = true;
    pending.push(start);

    while (!pending.empty()) {
        const int vertex = pending.front();
        pending.pop();
        order.push_back(vertex);
        for (const auto& [next, weight] : graph.neighbours(vertex)) {
            (void)weight;
            const std::size_t index = static_cast<std::size_t>(next);
            if (!visited[index]) {
                visited[index] = true;
                pending.push(next);
            }
        }
    }
    return order;
}

std::vector<int> depth_first_search(const WeightedGraph& graph, int start) {
    if (start < 0 || static_cast<std::size_t>(start) >= graph.size()) {
        throw std::out_of_range("Start vertex is outside the graph.");
    }
    std::vector<bool> visited(graph.size(), false);
    std::vector<int> pending{start};
    std::vector<int> order;

    while (!pending.empty()) {
        const int vertex = pending.back();
        pending.pop_back();
        const std::size_t index = static_cast<std::size_t>(vertex);
        if (visited[index]) continue;
        visited[index] = true;
        order.push_back(vertex);

        const auto& adjacent = graph.neighbours(vertex);
        for (auto it = adjacent.rbegin(); it != adjacent.rend(); ++it) {
            if (!visited[static_cast<std::size_t>(it->first)]) {
                pending.push_back(it->first);
            }
        }
    }
    return order;
}

std::vector<std::vector<int>> connected_components(const WeightedGraph& graph) {
    std::vector<bool> visited(graph.size(), false);
    std::vector<std::vector<int>> components;
    for (std::size_t start = 0; start < graph.size(); ++start) {
        if (visited[start]) continue;
        std::vector<int> component;
        std::queue<int> pending;
        pending.push(static_cast<int>(start));
        visited[start] = true;
        while (!pending.empty()) {
            const int vertex = pending.front();
            pending.pop();
            component.push_back(vertex);
            for (const auto& [next, weight] : graph.neighbours(vertex)) {
                (void)weight;
                const std::size_t index = static_cast<std::size_t>(next);
                if (!visited[index]) {
                    visited[index] = true;
                    pending.push(next);
                }
            }
        }
        components.push_back(std::move(component));
    }
    return components;
}

std::vector<long long> dijkstra(const WeightedGraph& graph, int source) {
    if (source < 0 || static_cast<std::size_t>(source) >= graph.size()) {
        throw std::out_of_range("Source vertex is outside the graph.");
    }
    constexpr long long INF = std::numeric_limits<long long>::max() / 4;
    std::vector<long long> distance(graph.size(), INF);
    using Entry = std::pair<long long, int>;
    std::priority_queue<Entry, std::vector<Entry>, std::greater<Entry>> pending;
    distance[static_cast<std::size_t>(source)] = 0;
    pending.push({0, source});

    while (!pending.empty()) {
        const auto [current_distance, vertex] = pending.top();
        pending.pop();
        if (current_distance != distance[static_cast<std::size_t>(vertex)]) continue;

        for (const auto& [next, weight] : graph.neighbours(vertex)) {
            const long long edge_cost = static_cast<long long>(weight);
            if (current_distance > INF - edge_cost) continue;
            const long long candidate = current_distance + edge_cost;
            const std::size_t next_index = static_cast<std::size_t>(next);
            if (candidate < distance[next_index]) {
                distance[next_index] = candidate;
                pending.push({candidate, next});
            }
        }
    }
    return distance;
}

class DisjointSet {
    std::vector<int> parent_;
    std::vector<int> size_;

public:
    explicit DisjointSet(std::size_t count)
        : parent_(count), size_(count, 1) {
        for (std::size_t i = 0; i < count; ++i) {
            parent_[i] = static_cast<int>(i);
        }
    }

    int find(int value) {
        const std::size_t index = static_cast<std::size_t>(value);
        if (parent_[index] != value) parent_[index] = find(parent_[index]);
        return parent_[index];
    }

    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (size_[static_cast<std::size_t>(a)] < size_[static_cast<std::size_t>(b)]) {
            std::swap(a, b);
        }
        parent_[static_cast<std::size_t>(b)] = a;
        size_[static_cast<std::size_t>(a)] += size_[static_cast<std::size_t>(b)];
        return true;
    }
};

struct SpanningForest {
    long long total_weight = 0;
    std::vector<WeightedEdge> selected;
    bool connected = false;
};

SpanningForest kruskal_mst(const WeightedGraph& graph) {
    std::vector<WeightedEdge> edges = graph.edges();
    std::sort(edges.begin(), edges.end(),
              [](const WeightedEdge& a, const WeightedEdge& b) {
                  return a.weight < b.weight;
              });

    DisjointSet components(graph.size());
    SpanningForest result;
    for (const auto& edge : edges) {
        if (components.unite(edge.from, edge.to)) {
            result.selected.push_back(edge);
            result.total_weight += static_cast<long long>(edge.weight);
        }
    }
    result.connected = graph.size() == 0 ||
        result.selected.size() + 1 == graph.size();
    return result;
}

static void test_search_and_sort() {
    const std::vector<int> values{2, 4, 7, 9, 13, 18};
    assert(linear_search(values, 13).index == 4);
    assert(!linear_search(values, 5).index.has_value());
    assert(binary_search_trace(values, 13).index == 4);
    assert(!binary_search_trace(values, 5).index.has_value());
    assert(!binary_search_trace({}, 1).index.has_value());

    std::vector<int> insertion{5, 2, 4, 2};
    insertion_sort(insertion);
    assert((insertion == std::vector<int>{2, 2, 4, 5}));

    std::vector<int> merging{9, -1, 4, 4, 2, 0};
    merge_sort(merging);
    assert((merging == std::vector<int>{-1, 0, 2, 4, 4, 9}));
}

static void test_greedy_and_dynamic_programming() {
    const auto chosen = select_activities({
        {1, 4}, {3, 5}, {0, 6}, {5, 7}, {8, 9}, {5, 9}
    });
    assert(chosen.size() == 3);
    assert(chosen[0].start == 1 && chosen[0].finish == 4);
    assert(chosen[1].start == 5 && chosen[1].finish == 7);
    assert(chosen[2].start == 8 && chosen[2].finish == 9);

    assert(knapsack_01({2, 3, 4, 5}, {3, 4, 5, 6}, 5) == 7);
    assert(knapsack_01({}, {}, 10) == 0);
    assert(knapsack_01({6}, {10}, 5) == 0);
}

static WeightedGraph sample_graph() {
    WeightedGraph graph(5);
    graph.add_undirected_edge(0, 1, 1);
    graph.add_undirected_edge(1, 2, 2);
    graph.add_undirected_edge(0, 2, 4);
    graph.add_undirected_edge(2, 3, 1);
    graph.add_undirected_edge(1, 3, 5);
    return graph;
}

static void test_graph_algorithms() {
    const WeightedGraph graph = sample_graph();
    assert((breadth_first_search(graph, 0) == std::vector<int>{0, 1, 2, 3}));
    assert(!depth_first_search(graph, 0).empty());
    assert(connected_components(graph).size() == 2); // Vertex 4 is isolated.

    const auto distance = dijkstra(graph, 0);
    assert(distance[0] == 0);
    assert(distance[1] == 1);
    assert(distance[2] == 3);
    assert(distance[3] == 4);
    assert(distance[4] == std::numeric_limits<long long>::max() / 4);

    const auto forest = kruskal_mst(graph);
    assert(forest.connected == false); // The isolated vertex makes a forest.
    assert(forest.selected.size() == 3);
    assert(forest.total_weight == 4);
}

static void test_invalid_graph_input() {
    WeightedGraph graph(2);
    bool negative_rejected = false;
    try {
        graph.add_undirected_edge(0, 1, -1);
    } catch (const std::invalid_argument&) {
        negative_rejected = true;
    }
    assert(negative_rejected);
}

static void run_tests() {
    test_search_and_sort();
    test_greedy_and_dynamic_programming();
    test_graph_algorithms();
    test_invalid_graph_input();
    std::cout << "All CSC-201 LAB-02 tests passed.\n";
}

int main(int argc, char* argv[]) {
    if (argc > 1 && std::string(argv[1]) == "--self-test") {
        run_tests();
        return 0;
    }

    std::vector<int> values{9, 3, 6, 1, 7};
    const SortStats stats = merge_sort(values);
    std::cout << "Sorted values:";
    for (int value : values) std::cout << ' ' << value;
    std::cout << "\nMerge-sort comparisons: " << stats.comparisons
              << ", writes: " << stats.writes << '\n';

    const WeightedGraph graph = sample_graph();
    const auto distances = dijkstra(graph, 0);
    std::cout << "Dijkstra distances from vertex 0:";
    for (std::size_t i = 0; i < distances.size(); ++i) {
        if (distances[i] == std::numeric_limits<long long>::max() / 4) {
            std::cout << " unreachable";
        } else {
            std::cout << ' ' << distances[i];
        }
    }
    std::cout << "\nAll algorithms run under their stated preconditions.\n";
    return 0;
}
