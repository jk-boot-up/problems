package com.jk.explore.problems.leetcode.p1716.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LeetcodeBankTest {

    private final LeetcodeBank solution = new LeetcodeBank();

    @Test
    void examples() {
        assertEquals(10, solution.totalMoney(4));
        assertEquals(37, solution.totalMoney(10));
        assertEquals(96, solution.totalMoney(20));
        assertEquals(28, solution.totalMoney(7));
    }
}
