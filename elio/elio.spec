# renovate: datasource=github-tags depName=elio-fm/elio
%global release_commit 01d140200c481e63effdd97c13132a5f28c6d518

Name:           elio
Version:        1.16.0
Release:        1%{dist}
Summary:        Terminal-native file manager with rich previews and inline images

License:        MIT
URL:            https://github.com/elio-fm/elio
Source0:        %{url}/archive/%{release_commit}.tar.gz
Source1:        %{name}-vendor.tar.xz
Source2:        vendor.toml
Source3:        checksums.txt
Patch:          desktop-entry.patch

BuildRequires:  cargo-rpm-macros
BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  gcc
BuildRequires:  pkgconf-pkg-config
BuildRequires:  zstd
BuildRequires:  desktop-file-utils
Requires:       hicolor-icon-theme

%description
elio is a snappy, batteries-included terminal file manager with rich previews,
inline images, bulk actions, and trash support.

%prep
(cd %{_sourcedir} && sha512sum -c %{SOURCE3}) || exit 1
%autosetup -n %{name}-%{release_commit} -a1 -p1
%cargo_prep -N
cat %{SOURCE2} >> .cargo/config.toml

%build
%cargo_build

%install
install -Dpm0755 target/rpm/%{name} %{buildroot}%{_bindir}/%{name}
install -Dpm0644 packaging/linux/%{name}.desktop %{buildroot}%{_datadir}/applications/%{name}.desktop
for size in 48 128 256 512; do
    install -Dpm0644 packaging/linux/icons/hicolor/${size}x${size}/apps/%{name}.png %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/%{name}.png
done

%check
desktop-file-validate packaging/linux/%{name}.desktop

%files
%license LICENSE-MIT
%doc README.md CHANGELOG.md
%{_bindir}/elio
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.png

%changelog
