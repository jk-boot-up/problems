package com.jk.explore.problems.leetcode.p3202.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ValidSubsequenceTwoTest {

    private final ValidSubsequenceTwo solution = new ValidSubsequenceTwo();

    @Test
    void examples() {
        assertEquals(5, solution.maximumLength(new int[]{1, 2, 3, 4, 5}, 2));
        assertEquals(4, solution.maximumLength(new int[]{1, 4, 2, 3, 1, 4}, 3));
        assertEquals(3, solution.maximumLength(new int[]{7, 9, 2}, 1));
        assertEquals(2, solution.maximumLength(new int[]{1, 2}, 10));
    }
}
