{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMkC+GltOOnJlfkQ4FK0CUD",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/ThoutireddySahasra/25WH1A05N7-AI_Lab/blob/main/grid_dfs.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Q0oiGY99DAxS",
        "outputId": "8e843be4-4b77-4dc4-81a4-4c534f16e61c"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Visited: A\n",
            "Cost: 0\n",
            "Visited: B\n",
            "Cost: 5\n",
            "Visited: D\n",
            "Cost: 10\n",
            "Visited: C\n",
            "Cost: 3\n",
            "\n",
            "DFS traversal: ['A', 'B', 'D', 'C']\n",
            "Total traversal cost: 18\n"
          ]
        }
      ],
      "source": [
        "graph={\n",
        "    'A':['B','C'],\n",
        "    'B':['D'],\n",
        "    'C':[],\n",
        "    'D':[]\n",
        "}\n",
        "cost={\n",
        "    'A':0,\n",
        "    'B':5,\n",
        "    'C':3,\n",
        "    'D':10\n",
        "}\n",
        "stack=['A']\n",
        "visited=[]\n",
        "total_cost=0\n",
        "while len(stack)>0:\n",
        "    current=stack.pop()\n",
        "    if current not in visited:\n",
        "        visited.append(current)\n",
        "        total_cost+=cost[current]\n",
        "        print(\"Visited:\",current)\n",
        "        print(\"Cost:\",cost[current])\n",
        "        for neighbour in reversed(graph[current]):\n",
        "            if neighbour not in visited:\n",
        "                stack.append(neighbour)\n",
        "print(\"\\nDFS traversal:\",visited)\n",
        "print(\"Total traversal cost:\",total_cost)"
      ]
    }
  ]
}