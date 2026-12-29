package com.jk.explore.problems.leetcode.p0829.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ConsecutiveNumbersSumTest {

    private final ConsecutiveNumbersSum solution = new ConsecutiveNumbersSum();

    @Test
    void examples() {
        assertEquals(2, solution.consecutiveNumbersSum(5));
        assertEquals(3, solution.consecutiveNumbersSum(9));
        assertEquals(4, solution.consecutiveNumbersSum(15));
        assertEquals(1, solution.consecutiveNumbersSum(16));
        assertEquals(6, solution.consecutiveNumbersSum(90));
    }
}
