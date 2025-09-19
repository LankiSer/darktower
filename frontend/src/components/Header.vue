<template>
  <header class="header">
    <div class="container header__inner">
      <h1 class="logo">DarkTower</h1>
      <nav>
        <router-link to="/">World</router-link>
        <router-link to="/register">Register</router-link>
        <router-link to="/login">Login</router-link>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.header { background: var(--bg-900); color: var(--text-100); padding: 12px 0; }
.header__inner { display:flex; justify-content:space-between; align-items:center; }
.logo { font-weight:700; }
nav a { margin-left:12px; color:inherit; text-decoration:none; }
</style>
