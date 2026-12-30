package com.jk.explore.problems.leetcode.p0811.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class SubdomainVisits {

    private static class Node {
        final TreeMap<String, Node> children = new TreeMap<>();
        int visits;
    }

    public List<String> subdomainVisits(String[] cpdomains) {
        Node root = new Node();
        for (String entry : cpdomains) {
            String[] parts = entry.split("[ .]");
            Node node = root;
            for (int i = parts.length - 1; i > 0; i--) {
                node = node.children.computeIfAbsent(parts[i], k -> new Node());
                node.visits += Integer.parseInt(parts[0]);
            }
        }
        List<String> out = new ArrayList<>();
        collect(root, "", out);
        return out;
    }

    private void collect(Node node, String domain, List<String> out) {
        for (Map.Entry<String, Node> child : node.children.entrySet()) {
            String name = child.getKey() + domain;
            out.add(child.getValue().visits + " " + name);
            collect(child.getValue(), "." + name, out);
        }
    }
}
