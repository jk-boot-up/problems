package com.jk.explore.problems.leetcode.p1796.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SecondLargestDigitTest {

    private final SecondLargestDigit solution = new SecondLargestDigit();

    @Test
    void examples() {
        assertEquals(2, solution.secondHighest("dfa12321afd"));
        assertEquals(-1, solution.secondHighest("abc1111"));
        assertEquals(-1, solution.secondHighest("xyz"));
        assertEquals(8, solution.secondHighest("8a9"));
        assertEquals(0, solution.secondHighest("ck077"));
    }
}
