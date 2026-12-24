%global debug_package %{nil}

Name:           teip
Version:        2.3.3
Release:        1%{?dist}
Summary:        Masking tape to help commands "do one thing well"

License:        MIT
URL:            https://github.com/greymd/teip
Source0:        %{url}/archive/v%{version}.tar.gz

BuildRequires:  clang

%description
Masking tape to help commands "do one thing well"

%prep
%autosetup

# use latest stable version from rustup
curl -Lf "https://sh.rustup.rs" | sh -s -- --profile minimal -y

%build
source ~/.cargo/env
cargo +stable build --release --all-features

%check
source ~/.cargo/env
# disabled for now due to incomplete write bug
# see https://github.com/greymd/teip/pull/76
#cargo +stable test --all-features

%install
# bin
install -Dpm 755 -t %{buildroot}%{_bindir}/ target/release/%{name}

# manpage
install -Dpm 644 -t %{buildroot}%{_mandir}/man1/ man/%{name}.1

# completions
install -Dpm 644 -t %{buildroot}%{_datadir}/bash-completion/completions/ completion/bash/%{name}
install -Dpm 644 -t %{buildroot}%{_datadir}/fish/completions/ completion/fish/%{name}.fish
install -Dpm 644 -t %{buildroot}%{_datadir}/zsh/site-functions/ completion/zsh/_%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*
%{_datadir}/bash-completion/completions/%{name}
%{_datadir}/fish/completions/%{name}.fish
%{_datadir}/zsh/site-functions/_%{name}

%changelog
* Thu Dec 24 2026 cyqsimon - 2.3.3-1
- Release 2.3.3
