package com.jk.explore.problems.leetcode.p1404.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StepsToOneTest {

    private final StepsToOne solution = new StepsToOne();

    @Test
    void examples() {
        assertEquals(6, solution.numSteps("1101"));
        assertEquals(1, solution.numSteps("10"));
        assertEquals(0, solution.numSteps("1"));
        assertEquals(9, solution.numSteps("11111111"));
    }
}
