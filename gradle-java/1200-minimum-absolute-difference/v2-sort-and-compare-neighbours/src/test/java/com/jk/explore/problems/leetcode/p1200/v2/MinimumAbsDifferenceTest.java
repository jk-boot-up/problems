package com.jk.explore.problems.leetcode.p1200.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class MinimumAbsDifferenceTest {

    private final MinimumAbsDifference solution = new MinimumAbsDifference();

    @Test
    void examples() {
        assertEquals(List.of(List.of(1, 2), List.of(2, 3), List.of(3, 4)), solution.minimumAbsDifference(new int[]{4, 2, 1, 3}));
        assertEquals(List.of(List.of(1, 3)), solution.minimumAbsDifference(new int[]{1, 3, 6, 10, 15}));
        assertEquals(List.of(List.of(-14, -10), List.of(19, 23), List.of(23, 27)), solution.minimumAbsDifference(new int[]{3, 8, -10, 23, 19, -4, -14, 27}));
    }
}
