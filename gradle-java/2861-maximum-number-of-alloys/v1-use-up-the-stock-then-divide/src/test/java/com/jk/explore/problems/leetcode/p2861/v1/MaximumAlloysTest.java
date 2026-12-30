package com.jk.explore.problems.leetcode.p2861.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class MaximumAlloysTest {

    private final MaximumAlloys solution = new MaximumAlloys();

    @Test
    void examples() {
        assertEquals(2, solution.maxNumberOfAlloys(3, 2, 15, List.of(List.of(1, 1, 1), List.of(1, 1, 10)), List.of(0, 0, 0), List.of(1, 2, 3)));
        assertEquals(5, solution.maxNumberOfAlloys(3, 2, 15, List.of(List.of(1, 1, 1), List.of(1, 1, 10)), List.of(0, 0, 100), List.of(1, 2, 3)));
        assertEquals(2, solution.maxNumberOfAlloys(2, 3, 10, List.of(List.of(2, 1), List.of(1, 2), List.of(1, 1)), List.of(1, 1), List.of(5, 5)));
        assertEquals(0, solution.maxNumberOfAlloys(1, 1, 0, List.of(List.of(1)), List.of(0), List.of(1)));
    }
}
