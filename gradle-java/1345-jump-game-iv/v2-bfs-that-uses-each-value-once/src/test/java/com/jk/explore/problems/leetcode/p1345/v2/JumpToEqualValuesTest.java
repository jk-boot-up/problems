package com.jk.explore.problems.leetcode.p1345.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class JumpToEqualValuesTest {

    private final JumpToEqualValues solution = new JumpToEqualValues();

    @Test
    void examples() {
        assertEquals(3, solution.minJumps(new int[]{100, -23, -23, 404, 100, 23, 23, 23, 3, 404}));
        assertEquals(0, solution.minJumps(new int[]{7}));
        assertEquals(1, solution.minJumps(new int[]{7, 6, 9, 6, 9, 6, 9, 7}));
        assertEquals(2, solution.minJumps(new int[]{6, 1, 9}));
        assertEquals(3, solution.minJumps(new int[]{11, 22, 7, 7, 7, 7, 7, 7, 7, 22, 13}));
    }
}
