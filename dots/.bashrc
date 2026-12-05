[[ $- != *i* ]] && return
if [ -d "$HOME/.config/bashrc.d" ]; then
    for rc in "$HOME/.config/bashrc.d"/*.sh; do
        [ -r "$rc" ] && source "$rc"
    done
fi