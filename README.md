# nixium
A "package manager" that works ONLY on nixOS, and adds packages automatically to a seperate configuration.

# Why use this?
If you ACTUALLY want to learn nixOS, do NOT use this.
You can use this if you already know the Nix language but enjoy an imperative package manager (like apt, pacman and portage) instead of the Nix package manager.

# Disclaimers
- This is not an active repo, since this is already the only thing you really expect from a package manager. If nixOS will switch something in their syntax, I will update this repo, but this is not an INCREDIBLY active repo.

- This DOES NOT add your packages to the configuration.nix. You have to include the nixium.nix file into your configuration.nix, and Nixium will add the packages to the nixium.nix instead of the main configuration file, to not break your main configuration file.
