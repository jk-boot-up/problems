package com.jk.explore.problems.leetcode.p1718.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DistancedSequenceTest {

    private final DistancedSequence solution = new DistancedSequence();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 1, 2, 3, 2}, solution.constructDistancedSequence(3));
        assertArrayEquals(new int[]{5, 3, 1, 4, 3, 5, 2, 4, 2}, solution.constructDistancedSequence(5));
        assertArrayEquals(new int[]{1}, solution.constructDistancedSequence(1));
        assertArrayEquals(new int[]{2, 1, 2}, solution.constructDistancedSequence(2));
    }
}
