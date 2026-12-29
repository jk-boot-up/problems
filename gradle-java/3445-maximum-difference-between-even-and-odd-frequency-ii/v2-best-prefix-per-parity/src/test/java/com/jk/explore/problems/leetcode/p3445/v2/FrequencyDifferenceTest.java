package com.jk.explore.problems.leetcode.p3445.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FrequencyDifferenceTest {

    private final FrequencyDifference solution = new FrequencyDifference();

    @Test
    void examples() {
        assertEquals(-1, solution.maxDifference("12233", 4));
        assertEquals(1, solution.maxDifference("1122211", 3));
        assertEquals(-1, solution.maxDifference("110", 3));
        assertEquals(1, solution.maxDifference("0012031220143", 5));
    }
}
