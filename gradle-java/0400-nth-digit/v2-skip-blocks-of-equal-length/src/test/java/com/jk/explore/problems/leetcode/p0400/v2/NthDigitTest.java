package com.jk.explore.problems.leetcode.p0400.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NthDigitTest {

    private final NthDigit solution = new NthDigit();

    @Test
    void examples() {
        assertEquals(3, solution.findNthDigit(3));
        assertEquals(0, solution.findNthDigit(11));
        assertEquals(9, solution.findNthDigit(9));
        assertEquals(1, solution.findNthDigit(1000000));
        assertEquals(2, solution.findNthDigit(2147483647));
    }
}
