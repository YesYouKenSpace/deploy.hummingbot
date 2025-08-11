vim.keymap.set("n", "<leader>sg", function()
	local builtin = require("telescope.builtin")
	local success, res = pcall(require("telescope").extensions.live_grep_args.live_grep_args, {
		prompt_title = 'Live Grep (-t type/language, -T type/language to exclude, -g globs e.g. "*.go", "!*.go")',
		search_dirs = { ".", ".deps", "bots/instances/*" },
	})
	if not success then
		builtin.live_grep()
	end
end, { desc = "[S]earch by [G]rep" })

vim.keymap.set("n", "<leader>sf", function()
	local builtin = require("telescope.builtin")
	builtin.find_files({
		follow = true,
		search_dirs = { ".", ".deps", "./bots/instances/*" },
		hidden = true,
	})
end, { desc = "[S]earch [F]iles" })

vim.keymap.set("n", "<leader>si", function()
	local builtin = require("telescope.builtin")
	builtin.find_files({
		follow = true,
		search_dirs = { "./bots/instances/" },
		hidden = true,
		no_ignore = true,
	})
end, { desc = "[S]earch [I]nstances" })
