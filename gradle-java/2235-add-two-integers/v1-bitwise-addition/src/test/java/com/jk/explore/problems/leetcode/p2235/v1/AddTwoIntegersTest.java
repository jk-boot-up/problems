package com.jk.explore.problems.leetcode.p2235.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AddTwoIntegersTest {

    private final AddTwoIntegers solution = new AddTwoIntegers();

    @Test
    void examples() {
        assertEquals(17, solution.sum(12, 5));
        assertEquals(-6, solution.sum(-10, 4));
        assertEquals(0, solution.sum(-7, 7));
        assertEquals(-200, solution.sum(-100, -100));
    }
}
