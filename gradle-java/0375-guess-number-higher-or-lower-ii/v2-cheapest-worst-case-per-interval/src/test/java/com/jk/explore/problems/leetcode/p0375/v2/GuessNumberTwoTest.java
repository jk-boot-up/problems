package com.jk.explore.problems.leetcode.p0375.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GuessNumberTwoTest {

    private final GuessNumberTwo solution = new GuessNumberTwo();

    @Test
    void examples() {
        assertEquals(16, solution.getMoneyAmount(10));
        assertEquals(0, solution.getMoneyAmount(1));
        assertEquals(1, solution.getMoneyAmount(2));
        assertEquals(10, solution.getMoneyAmount(7));
    }
}
