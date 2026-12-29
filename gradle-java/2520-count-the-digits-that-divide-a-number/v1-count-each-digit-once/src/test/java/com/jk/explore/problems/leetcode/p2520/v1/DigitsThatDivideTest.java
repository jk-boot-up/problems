package com.jk.explore.problems.leetcode.p2520.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DigitsThatDivideTest {

    private final DigitsThatDivide solution = new DigitsThatDivide();

    @Test
    void examples() {
        assertEquals(1, solution.countDigits(7));
        assertEquals(2, solution.countDigits(121));
        assertEquals(4, solution.countDigits(1248));
        assertEquals(0, solution.countDigits(757));
    }
}
