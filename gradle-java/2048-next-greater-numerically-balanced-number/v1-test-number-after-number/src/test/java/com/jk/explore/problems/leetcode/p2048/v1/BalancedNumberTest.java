package com.jk.explore.problems.leetcode.p2048.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BalancedNumberTest {

    private final BalancedNumber solution = new BalancedNumber();

    @Test
    void examples() {
        assertEquals(22, solution.nextBeautifulNumber(1));
        assertEquals(1333, solution.nextBeautifulNumber(1000));
        assertEquals(3133, solution.nextBeautifulNumber(3000));
        assertEquals(1, solution.nextBeautifulNumber(0));
        assertEquals(1224444, solution.nextBeautifulNumber(1000000));
        assertEquals(122, solution.nextBeautifulNumber(22));
    }
}
