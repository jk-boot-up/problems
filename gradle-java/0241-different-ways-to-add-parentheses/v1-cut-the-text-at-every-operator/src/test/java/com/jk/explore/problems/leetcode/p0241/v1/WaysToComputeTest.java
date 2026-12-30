package com.jk.explore.problems.leetcode.p0241.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class WaysToComputeTest {

    private final WaysToCompute solution = new WaysToCompute();

    private List<Integer> sorted(String expression) {
        List<Integer> out = new ArrayList<>(solution.diffWaysToCompute(expression));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of(0, 2), sorted("2-1-1"));
        assertEquals(List.of(-34, -14, -10, -10, 10), sorted("2*3-4*5"));
        assertEquals(List.of(11), sorted("11"));
    }
}
