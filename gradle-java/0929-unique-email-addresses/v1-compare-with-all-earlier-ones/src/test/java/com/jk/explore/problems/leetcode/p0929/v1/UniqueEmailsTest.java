package com.jk.explore.problems.leetcode.p0929.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class UniqueEmailsTest {

    private final UniqueEmails solution = new UniqueEmails();

    @Test
    void examples() {
        assertEquals(2, solution.numUniqueEmails(new String[]{"test.email+alex@leetcode.com","test.e.mail+bob.cathy@leetcode.com","testemail+david@lee.tcode.com"}));
        assertEquals(3, solution.numUniqueEmails(new String[]{"a@leetcode.com","b@leetcode.com","c@leetcode.com"}));
        assertEquals(1, solution.numUniqueEmails(new String[]{"a.b@x.com","ab+@x.com","a.b.+c.d@x.com"}));
    }
}
