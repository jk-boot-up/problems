package com.jk.explore.problems.leetcode.p0989.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class AddToArrayFormTest {

    private final AddToArrayForm solution = new AddToArrayForm();

    @Test
    void examples() {
        assertEquals(List.of(1, 2, 3, 4), solution.addToArrayForm(new int[]{1, 2, 0, 0}, 34));
        assertEquals(List.of(4, 5, 5), solution.addToArrayForm(new int[]{2, 7, 4}, 181));
        assertEquals(List.of(1, 0, 2, 1), solution.addToArrayForm(new int[]{2, 1, 5}, 806));
        assertEquals(List.of(1, 0, 0, 0, 0), solution.addToArrayForm(new int[]{0}, 10000));
    }
}
