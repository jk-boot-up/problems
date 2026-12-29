package com.jk.explore.problems.leetcode.p1446.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PowerOfStringTest {

    private final PowerOfString solution = new PowerOfString();

    @Test
    void examples() {
        assertEquals(2, solution.maxPower("leetcode"));
        assertEquals(5, solution.maxPower("abbcccddddeeeeedcba"));
        assertEquals(1, solution.maxPower("j"));
    }
}
