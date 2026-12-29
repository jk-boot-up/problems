package com.jk.explore.problems.leetcode.p1614.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxNestingDepthTest {

    private final MaxNestingDepth solution = new MaxNestingDepth();

    @Test
    void examples() {
        assertEquals(3, solution.maxDepth("(1+(2*3)+((8)/4))+1"));
        assertEquals(3, solution.maxDepth("(1)+((2))+(((3)))"));
        assertEquals(3, solution.maxDepth("()(())((()()))"));
        assertEquals(0, solution.maxDepth("1+2"));
    }
}
