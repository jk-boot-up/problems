package com.jk.explore.problems.leetcode.p1202.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class SmallestStringWithSwapsTest {

    private final SmallestStringWithSwaps solution = new SmallestStringWithSwaps();

    @Test
    void examples() {
        assertEquals("bacd", solution.smallestStringWithSwaps("dcab", List.of(List.of(0, 3), List.of(1, 2))));
        assertEquals("abcd", solution.smallestStringWithSwaps("dcab", List.of(List.of(0, 3), List.of(1, 2), List.of(0, 2))));
        assertEquals("abc", solution.smallestStringWithSwaps("cba", List.of(List.of(0, 1), List.of(1, 2))));
        assertEquals("zyx", solution.smallestStringWithSwaps("zyx", List.of()));
    }
}
