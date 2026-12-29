package com.jk.explore.problems.leetcode.p1854.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumPopulationYearTest {

    private final MaximumPopulationYear solution = new MaximumPopulationYear();

    @Test
    void examples() {
        assertEquals(1993, solution.maximumPopulation(new int[][]{{1993, 1999}, {2000, 2010}}));
        assertEquals(1960, solution.maximumPopulation(new int[][]{{1950, 1961}, {1960, 1971}, {1970, 1981}}));
        assertEquals(1950, solution.maximumPopulation(new int[][]{{1950, 2050}}));
    }
}
