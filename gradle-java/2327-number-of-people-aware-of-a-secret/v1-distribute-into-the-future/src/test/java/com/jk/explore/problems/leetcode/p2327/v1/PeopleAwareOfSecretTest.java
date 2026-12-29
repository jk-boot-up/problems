package com.jk.explore.problems.leetcode.p2327.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PeopleAwareOfSecretTest {

    private final PeopleAwareOfSecret solution = new PeopleAwareOfSecret();

    @Test
    void examples() {
        assertEquals(5, solution.peopleAwareOfSecret(6, 2, 4));
        assertEquals(6, solution.peopleAwareOfSecret(4, 1, 3));
        assertEquals(653668527, solution.peopleAwareOfSecret(684, 18, 496));
    }
}
