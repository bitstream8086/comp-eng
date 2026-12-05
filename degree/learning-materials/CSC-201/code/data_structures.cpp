// CSC-201 LAB-01 — Data structures and representation
// Build: g++ -std=c++17 -Wall -Wextra -Wpedantic -O0 -g data_structures.cpp -o data_structures
// Test:  ./data_structures --self-test
// This file is an instructional implementation, not a production container library.

#include <cassert>
#include <cstddef>
#include <functional>
#include <iostream>
#include <string>
#include <memory>
#include <optional>
#include <queue>
#include <stack>
#include <stdexcept>
#include <unordered_map>
#include <utility>
#include <vector>

class SinglyLinkedList {
    struct Node {
        int value;
        std::unique_ptr<Node> next;
        explicit Node(int v) : value(v), next(nullptr) {}
    };

    std::unique_ptr<Node> head_;
    std::size_t size_ = 0;

public:
    SinglyLinkedList() = default;
    SinglyLinkedList(const SinglyLinkedList&) = delete;
    SinglyLinkedList& operator=(const SinglyLinkedList&) = delete;

    void push_front(int value) {
        auto node = std::make_unique<Node>(value);
        node->next = std::move(head_);
        head_ = std::move(node);
        ++size_;
    }

    void push_back(int value) {
        auto node = std::make_unique<Node>(value);
        if (!head_) {
            head_ = std::move(node);
        } else {
            Node* current = head_.get();
            while (current->next) {
                current = current->next.get();
            }
            current->next = std::move(node);
        }
        ++size_;
    }

    std::optional<int> pop_front() {
        if (!head_) {
            return std::nullopt;
        }
        const int result = head_->value;
        head_ = std::move(head_->next);
        --size_;
        return result;
    }

    std::vector<int> values() const {
        std::vector<int> result;
        result.reserve(size_);
        for (const Node* current = head_.get(); current; current = current->next.get()) {
            result.push_back(current->value);
        }
        return result;
    }

    std::size_t size() const noexcept { return size_; }
    bool empty() const noexcept { return size_ == 0; }
};

class BinarySearchTree {
    struct Node {
        int key;
        std::unique_ptr<Node> left;
        std::unique_ptr<Node> right;
        explicit Node(int k) : key(k) {}
    };

    std::unique_ptr<Node> root_;

    static bool insert(std::unique_ptr<Node>& node, int key) {
        if (!node) {
            node = std::make_unique<Node>(key);
            return true;
        }
        if (key == node->key) {
            return false; // This implementation rejects duplicate keys.
        }
        return key < node->key ? insert(node->left, key) : insert(node->right, key);
    }

    static bool contains(const Node* node, int key) {
        while (node) {
            if (key == node->key) return true;
            node = key < node->key ? node->left.get() : node->right.get();
        }
        return false;
    }

    static void inorder(const Node* node, std::vector<int>& output) {
        if (!node) return;
        inorder(node->left.get(), output);
        output.push_back(node->key);
        inorder(node->right.get(), output);
    }

public:
    bool insert(int key) { return insert(root_, key); }
    bool contains(int key) const { return contains(root_.get(), key); }

    std::vector<int> inorder_values() const {
        std::vector<int> output;
        inorder(root_.get(), output);
        return output;
    }
};

// A deliberately small integer set using linear probing. Deletion/tombstones,
// resizing and adversarial hash resistance are outside this teaching example.
class LinearProbingSet {
    std::vector<std::optional<int>> slots_;
    std::size_t size_ = 0;

    std::size_t start_slot(int key) const {
        const unsigned long long magnitude = key < 0
            ? static_cast<unsigned long long>(-static_cast<long long>(key))
            : static_cast<unsigned long long>(key);
        return static_cast<std::size_t>(magnitude % slots_.size());
    }

public:
    explicit LinearProbingSet(std::size_t capacity) : slots_(capacity) {
        if (capacity == 0) {
            throw std::invalid_argument("Hash-table capacity must be positive.");
        }
    }

    bool insert(int key) {
        const std::size_t start = start_slot(key);
        for (std::size_t step = 0; step < slots_.size(); ++step) {
            const std::size_t index = (start + step) % slots_.size();
            if (!slots_[index]) {
                slots_[index] = key;
                ++size_;
                return true;
            }
            if (*slots_[index] == key) {
                return false;
            }
        }
        throw std::overflow_error("Hash table is full.");
    }

    bool contains(int key) const {
        const std::size_t start = start_slot(key);
        for (std::size_t step = 0; step < slots_.size(); ++step) {
            const std::size_t index = (start + step) % slots_.size();
            if (!slots_[index]) return false;
            if (*slots_[index] == key) return true;
        }
        return false;
    }

    std::size_t size() const noexcept { return size_; }
};

static void test_linked_list() {
    SinglyLinkedList list;
    assert(list.empty());
    assert(!list.pop_front().has_value());
    list.push_back(4);
    list.push_front(2);
    list.push_back(7);
    assert((list.values() == std::vector<int>{2, 4, 7}));
    assert(list.size() == 3);
    assert(list.pop_front() == 2);
    assert(list.pop_front() == 4);
    assert(list.pop_front() == 7);
    assert(list.empty());
}

static void test_bst() {
    BinarySearchTree tree;
    assert(!tree.contains(4));
    assert(tree.insert(8));
    assert(tree.insert(3));
    assert(tree.insert(10));
    assert(tree.insert(1));
    assert(tree.insert(6));
    assert(!tree.insert(6));
    assert(tree.contains(1));
    assert(!tree.contains(7));
    assert((tree.inorder_values() == std::vector<int>{1, 3, 6, 8, 10}));
}

static void test_hash_set() {
    LinearProbingSet set(5);
    assert(set.insert(10));
    assert(set.insert(15)); // Same starting slot as 10 for this capacity.
    assert(set.insert(20));
    assert(!set.insert(15));
    assert(set.contains(10));
    assert(set.contains(15));
    assert(set.contains(20));
    assert(!set.contains(25));
    assert(set.size() == 3);

    LinearProbingSet full(1);
    assert(full.insert(1));
    bool rejected = false;
    try {
        (void)full.insert(2);
    } catch (const std::overflow_error&) {
        rejected = true;
    }
    assert(rejected);
}

static void test_standard_adaptors() {
    std::stack<int> stack;
    stack.push(1);
    stack.push(2);
    assert(stack.top() == 2);
    stack.pop();
    assert(stack.top() == 1);

    std::queue<int> queue;
    queue.push(1);
    queue.push(2);
    assert(queue.front() == 1);
    queue.pop();
    assert(queue.front() == 2);

    std::priority_queue<int, std::vector<int>, std::greater<int>> minimum;
    minimum.push(7);
    minimum.push(2);
    minimum.push(5);
    assert(minimum.top() == 2);
}

static void run_tests() {
    test_linked_list();
    test_bst();
    test_hash_set();
    test_standard_adaptors();
    std::cout << "All CSC-201 LAB-01 tests passed.\n";
}

int main(int argc, char* argv[]) {
    if (argc > 1 && std::string(argv[1]) == "--self-test") {
        run_tests();
        return 0;
    }

    SinglyLinkedList list;
    list.push_back(4);
    list.push_front(2);
    list.push_back(7);

    BinarySearchTree tree;
    for (int value : {8, 3, 10, 1, 6}) tree.insert(value);

    LinearProbingSet set(7);
    for (int value : {10, 17, 24}) set.insert(value);

    std::cout << "Linked-list values:";
    for (int value : list.values()) std::cout << ' ' << value;
    std::cout << "\nBST in-order:";
    for (int value : tree.inorder_values()) std::cout << ' ' << value;
    std::cout << "\nHash-set contains 17: " << std::boolalpha << set.contains(17) << '\n';
    std::cout << "Demonstration uses a small teaching implementation; see LAB-01 for limits.\n";
    return 0;
}
