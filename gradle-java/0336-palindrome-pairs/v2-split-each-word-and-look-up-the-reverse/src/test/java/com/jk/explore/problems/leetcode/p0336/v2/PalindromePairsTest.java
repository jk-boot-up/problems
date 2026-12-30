package com.jk.explore.problems.leetcode.p0336.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class PalindromePairsTest {

    private final PalindromePairs solution = new PalindromePairs();

    private List<List<Integer>> solve(String... words) {
        List<List<Integer>> out = new ArrayList<>(solution.palindromePairs(words));
        out.sort(Comparator.comparing(Object::toString));
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of(List.of(0, 1), List.of(1, 0), List.of(2, 4), List.of(3, 2)), solve("abcd", "dcba", "lls", "s", "sssll"));
        assertEquals(List.of(List.of(0, 1), List.of(1, 0)), solve("bat", "tab", "cat"));
        assertEquals(List.of(List.of(0, 1), List.of(1, 0)), solve("a", ""));
        assertEquals(List.of(), solve("abc", "abd"));
    }
}
