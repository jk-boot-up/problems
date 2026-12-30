package com.jk.explore.problems.leetcode.p2197.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class ReplaceNonCoprimesTest {

    private final ReplaceNonCoprimes solution = new ReplaceNonCoprimes();

    @Test
    void examples() {
        assertEquals(List.of(12, 7, 6), solution.replaceNonCoprimes(new int[]{6, 4, 3, 2, 7, 6, 2}));
        assertEquals(List.of(2, 1, 1, 3), solution.replaceNonCoprimes(new int[]{2, 2, 1, 1, 3, 3, 3}));
        assertEquals(List.of(5), solution.replaceNonCoprimes(new int[]{5}));
        assertEquals(List.of(60), solution.replaceNonCoprimes(new int[]{4, 3, 5, 60}));
    }
}
