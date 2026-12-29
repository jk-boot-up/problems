package com.jk.explore.problems.leetcode.p0633.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SumOfSquareNumbersTest {

    private final SumOfSquareNumbers solution = new SumOfSquareNumbers();

    @Test
    void examples() {
        assertTrue(solution.judgeSquareSum(5));
        assertFalse(solution.judgeSquareSum(3));
        assertTrue(solution.judgeSquareSum(0));
        assertTrue(solution.judgeSquareSum(4));
        assertTrue(solution.judgeSquareSum(2147483600));
        assertFalse(solution.judgeSquareSum(2147483647));
    }
}
